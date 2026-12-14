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
- The hosted lanes are `fast`, `blitz` and `pass` by default (set
  `LANES_HOSTED` to change that). `pass` is a hosted lane on a flat-rate
  subscription plan, when the gateway has a combo of that name; without
  one, `lanes check` shows it as not ready and the other lanes still work.
- `--no-think` (local lane only) asks a Qwen3 model to skip its thinking
  step: much faster, a little less careful with counts. The local answer
  limit is 2048 tokens by default, 1024 with `--no-think`.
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
