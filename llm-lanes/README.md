# llm-lanes

Claude Code skill for handing cheap chores (summarise, classify, extract to
JSON, condense) to a cheaper model than the one the agent runs on, on a
machine with a [9Router](https://www.npmjs.com/package/9router) gateway and
[LM Studio](https://lmstudio.ai). It names three lanes (your own model, the
local GPU model, hosted combos), says which work belongs on which, and ships
a small helper.

## The helper

`scripts/lanes` needs bash, curl and jq (1.6 or newer).

```bash
scripts/lanes check
scripts/lanes ask local --file tickets.txt "Label each line bug, billing, feature or other. One label per line."
scripts/lanes ask fast --non-sensitive --file README.md "Summarise this in five bullet points."
```

- `lanes check` reports the health of the gateway and of LM Studio and says
  which lanes are ready. It sends no prompt.
- `lanes ask <lane>` sends one prompt and prints the answer. It refuses,
  before sending, a prompt that does not fit the lane, a hosted lane without
  `--non-sensitive`, and text that looks like a credential.
- The hosted lanes are `fast` and `blitz` by default (set `LANES_HOSTED`
  to change that). A lane named there that the gateway does not list shows
  as not ready in `lanes check`, and the other lanes still work.
- The local lane goes straight to LM Studio (`LANES_LMSTUDIO_URL`), with the
  LM Studio model id and no gateway key. The gateway drops the fields that
  switch thinking off and adds about 2,000 prompt tokens to each local
  request. Hosted lanes (`fast`, `blitz`) still go through the gateway.
- Thinking is off by default on the local lane: the request carries
  `"reasoning_effort": "none"` (Gemma 4 then uses 0 reasoning tokens).
  `--think` (local lane only, refused on hosted lanes) leaves the field out
  so the model thinks first: slower, better at counting and comparing. The
  local answer limit is 1024 tokens by default, 2048 with `--think`.
- `--no-think` is still accepted so old callers work. It adds Qwen's
  `/no_think` text only when the loaded model's id contains `qwen`.
- `lanes ask --json` also gives `reasoning_tokens` (from
  `usage.completion_tokens_details.reasoning_tokens`, or `null`).
- The local lane only uses the model that is already loaded. The helper
  never loads, unloads or configures a model. When more than one is loaded,
  `LANES_LOCAL_MODEL` names the one to use.
- It looks for the gateway at `127.0.0.1:20128` and for LM Studio at
  `127.0.0.1:8090`. The default port of LM Studio itself is 1234: set
  `LANES_LMSTUDIO_URL` (and `LANES_ROUTER_URL`) to match your machine.
- The gateway key comes from `NINEROUTER_API_KEY` (or the file named by
  `NINEROUTER_API_KEY_FILE`). It is never printed, never put on a command
  line, and only sent over https or to this machine. The helper reads no
  curl config file and bypasses proxy settings for a gateway on this machine.

Run `scripts/lanes help` for every option and environment variable. Once the
skill is installed, the helper sits in the skill's own folder, not on `PATH`:
call it as `<skill-dir>/scripts/lanes` (as a plugin,
`${CLAUDE_PLUGIN_ROOT}/scripts/lanes`).

## Tests

```bash
tests/run-tests.sh
```

The tests talk to a stand-in server on `127.0.0.1` (`tests/mock_gateway.py`,
python3 standard library). They use no real gateway, model or key.

## Install

```bash
claude plugin install llm-lanes@caboose-ai-skills
```
