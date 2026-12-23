#!/usr/bin/env python3
"""Stand-in for the gateway and for LM Studio. Used by run-tests.sh only.

Usage: mock_gateway.py PORTFILE LOGFILE

Listens on 127.0.0.1 on a free port and writes the port number to PORTFILE.
Every POST is appended to LOGFILE as one JSON line ("ambient" says whether an
X-Lanes-Ambient header arrived, which only a stray curl config would add). The
expected gateway key comes from the MOCK_KEY environment variable.

A path prefix selects a scenario, so one server can play several states:

  /api/v0/models          LM Studio with model m1 loaded (context 4096)
  /none/api/v0/models     LM Studio with nothing loaded
  /ghost/api/v0/models    LM Studio with a model the gateway does not list
  /noctx/api/v0/models    LM Studio with a loaded model and no context size
  /two/api/v0/models      LM Studio with models m1 and m2 both loaded
  /qwen/api/v0/models     LM Studio with model Qwen3-8B loaded (context 4096)
  /v1/models              gateway with combos fast, blitz, pass and local
  /nopass/v1/models       gateway with combos fast, blitz and local (no pass)
  /nolanes/v1/models      gateway that lists no combos
  /keyed/v1/models        gateway that answers 401 unless the key is sent
                          (also /keyed/api/version and /keyed/v1/chat/...)

Every GET is appended to LOGFILE.gets as one JSON line with its path and
whether it carried any Authorization header and the right key. GETs are kept
apart so that LOGFILE still counts prompts only. MOCK_HOST sets the address
to listen on, default 127.0.0.1.

LM Studio chat requests need no key; a request for the gateway does.
A marker word in the prompt selects the answer of POST /v1/chat/completions:
MOCK_LENGTH, MOCK_EMPTY, MOCK_500, MOCK_NOTJSON, MOCK_PARTS, MOCK_SLOW,
MOCK_BIGPROMPT, MOCK_WRAPPED (reply wrapped in {"data": ..., "success": true}),
MOCK_WRAPPED_ERR (wrapped error, no choices inside),
MOCK_REASONING / MOCK_REASONING_BIG (usage carries completion_tokens_details). Anything else gets a normal answer.
"""
import json
import os
import sys
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

KEY = os.environ.get("MOCK_KEY", "")
LOGFILE = None


def router_models(with_combos=True, with_pass=True):
    data = []
    if with_combos:
        data += [
            {"id": "fast", "object": "model", "owned_by": "combo", "context_length": 128000},
            {"id": "local", "object": "model", "owned_by": "combo", "context_length": 1000000},
            {"id": "blitz", "object": "model", "owned_by": "combo", "context_length": 64000},
        ]
    if with_combos and with_pass:
        data.append({"id": "pass", "object": "model", "owned_by": "combo", "context_length": 32000})
    data += [
        {"id": "local/m1", "object": "model", "owned_by": "local", "context_length": 1000000},
        {"id": "local/Qwen3-8B", "object": "model", "owned_by": "local", "context_length": 1000000},
        {"id": "local/m2", "object": "model", "owned_by": "local", "context_length": 262144},
        {"id": "oc/x-free", "object": "model", "owned_by": "oc", "context_length": 200000},
    ]
    return {"object": "list", "data": data}


def lm_models(scenario):
    m1 = {"id": "m1", "type": "llm", "state": "loaded", "quantization": "Q4_K_M",
          "max_context_length": 32768, "loaded_context_length": 4096}
    m2 = {"id": "m2", "type": "llm", "state": "not-loaded", "max_context_length": 40960}
    emb = {"id": "embed", "type": "embeddings", "state": "loaded",
           "max_context_length": 2048, "loaded_context_length": 2048}
    if scenario == "none":
        m1 = dict(m1, state="not-loaded")
        del m1["loaded_context_length"]
    elif scenario == "ghost":
        m1 = dict(m1, id="m9")
    elif scenario == "noctx":
        del m1["loaded_context_length"]
    elif scenario == "qwen":
        m1 = dict(m1, id="Qwen3-8B")
    elif scenario == "two":
        m2 = dict(m2, state="loaded", loaded_context_length=8192)
    return {"object": "list", "data": [emb, m1, m2]}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_json(self, status, obj):
        body = json.dumps(obj).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def send_text(self, status, text):
        body = text.encode()
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def scenario(self, suffix):
        """Return the path prefix before suffix, or None when it does not match."""
        if not self.path.endswith(suffix):
            return None
        return self.path[: -len(suffix)].strip("/")

    def auth_ok(self):
        return self.headers.get("Authorization", "") == "Bearer " + KEY and KEY != ""

    def do_GET(self):
        with open(LOGFILE + ".gets", "a") as log:
            log.write(json.dumps({"path": self.path, "auth_ok": self.auth_ok(),
                                  "auth_any": self.headers.get("Authorization") is not None}) + "\n")
        keyed = self.path.startswith("/keyed/")
        if keyed and not self.auth_ok():
            return self.send_json(401, {"error": {"message": "Missing API key",
                                                  "type": "authentication_error"}})
        s = self.scenario("/v1/models")
        if s is not None:
            return self.send_json(200, router_models(with_combos=(s != "nolanes"),
                                            with_pass=(s != "nopass")))
        if self.scenario("/api/version") is not None:
            return self.send_json(200, {"currentVersion": "9.9.9"})
        s = self.scenario("/api/v0/models")
        if s is not None:
            return self.send_json(200, lm_models(s))
        self.send_json(404, {"error": {"message": "not found"}})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length)
        auth_ok = self.auth_ok()
        try:
            body = json.loads(raw)
        except ValueError:
            body = None
        with open(LOGFILE, "a") as log:
            log.write(json.dumps({"path": self.path, "auth_ok": auth_ok, "body": body,
                                  "ambient": self.headers.get("X-Lanes-Ambient") is not None}) + "\n")
        if self.scenario("/v1/chat/completions") is None:
            return self.send_json(404, {"error": {"message": "not found"}})
        if body is None:
            return self.send_json(400, {"error": {"message": "bad json"}})
        # LM Studio takes no key; the gateway does. A request is for the
        # gateway when its model is a combo ("fast", "blitz", "pass") or has
        # the gateway's local prefix; anything else is an LM Studio model id.
        model = str(body.get("model"))
        for_gateway = model in ("fast", "blitz", "pass", "local") or model.startswith("local/")
        if (for_gateway or self.path.startswith("/keyed/")) and not auth_ok:
            return self.send_json(401, {"error": {"message": "Missing API key",
                                                  "type": "authentication_error"}})
        user = ""
        for m in body.get("messages", []):
            if m.get("role") == "user":
                user = m.get("content", "")
        if "MOCK_500" in user:
            return self.send_json(500, {"error": {"message": "upstream exploded"}})
        if "MOCK_NOTJSON" in user:
            return self.send_text(200, "data: this is not json\n\n")
        if "MOCK_SLOW" in user:
            time.sleep(1.5)
        content = "mock answer from " + str(body.get("model"))
        finish = "stop"
        prompt_tokens = max(1, len(user) // 4)
        if "MOCK_LENGTH" in user:
            content, finish = "partial ans", "length"
        if "MOCK_EMPTY" in user:
            content, finish = "", "length"
        if "MOCK_PARTS" in user:
            content = [{"type": "text", "text": "part one, "}, {"type": "text", "text": "part two"}]
        if "MOCK_BIGPROMPT" in user:
            prompt_tokens = 999999
        if "MOCK_REASONING" in user:
            details = {"reasoning_tokens": 3 if "MOCK_REASONING_BIG" in user else 0}
        else:
            details = None
        if "MOCK_WRAPPED_ERR" in user:
            return self.send_json(200, {"data": {"error": {"message": "wrapped upstream failure"}},
                                        "success": False})
        reply = {
            "id": "mock", "object": "chat.completion", "model": "upstream/" + str(body.get("model")),
            "choices": [{"index": 0, "finish_reason": finish,
                         "message": {"role": "assistant", "content": content}}],
            "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": 5,
                      "total_tokens": prompt_tokens + 5},
        }
        if details is not None:
            reply["usage"]["completion_tokens_details"] = details
        if "MOCK_WRAPPED" in user:
            reply = {"data": reply, "success": True, "object": "chat.completion", "created": 1797225677}
        self.send_json(200, reply)


def main():
    global LOGFILE
    if len(sys.argv) != 3:
        sys.exit("usage: mock_gateway.py PORTFILE LOGFILE")
    portfile, LOGFILE = sys.argv[1], sys.argv[2]
    server = ThreadingHTTPServer((os.environ.get("MOCK_HOST", "127.0.0.1"), 0), Handler)
    with open(portfile, "w") as f:
        f.write(str(server.server_address[1]))
    server.serve_forever()


if __name__ == "__main__":
    main()
