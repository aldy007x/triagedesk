# Building Blocks Tested

TriageDesk was built to exercise the OpenMinion 0.1 building blocks that a
small, real project actually touches. Environment for all findings:
OpenMinion **0.1.25** (PyPI), Python 3.12, Linux x86-64, local model via
Ollama (`qwen2.5:3b`, CPU inference), no cloud credentials.

## Used, and worked

| Block | How it was used | Result |
| --- | --- | --- |
| Agent execution | `Agent(...)` + `agent.run(...)` driving a 16-step tool loop (list → read → record × 5 issues) | Worked; the agent followed the workflow and recorded every issue once |
| Tools | Three custom `@tool` functions with typed signatures and docstrings | Worked; schemas were generated from annotations and the model called them with correct argument types |
| Permissions / action policy | `list_issues`/`read_issue` declared `min_scope="READ_ONLY", idempotent=True`; `record_triage` left as a plain write `@tool` | Worked exactly as documented: reads ran without a prompt, every write went through the approval callback |
| Approval callback | `agent.run(..., approval_callback=cb)` where `cb(action, payload, reason) -> bool` | Worked; the host could print, auto-approve (`--yes`), or prompt a human per write |
| Sessions | Fixed `session_id="triagedesk-main"` across separate processes | Worked; a later `--recall` run in a new process answered from the same session's context |
| Memory / durable state | OpenMinion's SQLite state under `.openminion/` plus the project's own ledger | Worked; state survived process restarts with zero setup |
| Provider abstraction | `ollama` provider, credential-free, `base_url` localhost | Worked; `setup --list-providers --json` gave a clean machine-readable catalog up front |
| Diagnostics | `openminion doctor --check-turn --json`, `status readiness` | Worked; structured findings with stable ids |
| Config | `openminion config init --provider ollama` → `.openminion/agents.json` | Worked; one command produced a complete, inspectable config |

## Rough edges and bugs found

1. **`pip install openminion` appears to hang on slow networks.**
   On a proxied connection, pip produced no output and no installed files
   for 6+ minutes (an `ESTABLISHED` proxy connection, nothing written).
   `uv pip install openminion` installed the identical tree in ~2 minutes.
   The README only documents pip/pipx/uv-tool paths. Suggest: mention `uv`
   as the fast path, or ship a lockfile-based install.

2. **Default Ollama settings are optimistic for CPU-only machines.**
   `config init --provider ollama` defaults to `llama3.1` (8B) with
   `timeout_seconds: 60`. On a small CPU-only box the 8B model does not fit
   comfortably and 60 s is short for a first token under load. We had to
   hand-edit `providers.ollama.model` → `qwen2.5:3b` and
   `timeout_seconds` → 240. Suggest: probe the machine at setup time, or
   default the Ollama model to a 3B-class model with a note.

3. **`openminion doctor` reports an identity-bundle error on a fresh
   config with no remediation hint.** First run of
   `doctor --check-turn --json` includes
   `identity bundle root not found: .../.openminion/identity/agents/openminion`
   in the bundle diagnostics. Nothing in the output says whether SDK-only
   users can ignore it (we could — runs worked). Suggest: downgrade to a
   warning with a "safe to ignore when …" note, or create the bundle during
   `config init`.

4. **The config file is large for a first-run experience.** The generated
   `agents.json` is ~300 lines; the three fields a beginner actually needs
   (provider, model, timeout) are buried among gateway/telemetry/channel
   settings. Suggest: a commented or layered example, or
   `openminion config set providers.ollama.model …` style CLI edits.

5. **Python SDK discovery requires reading package source.** The README's
   Python example is good, but it never states how `Agent()` resolves its
   config (profile name, `config_path`, `agent_id`) — the generated profile
   is named `openminion`, which is not obvious. We confirmed the lazy-export
   surface (`openminion/__init__.py`) by reading the installed package.
   Suggest: one short "SDK configuration resolution" section in the docs.

6. **`@tool` functions remain directly callable — undocumented, and great.**
   The decorated functions keep their Python callability, which made the
   tool layer unit-testable without a model (14 tests). Worth documenting
   as a supported testing pattern.

## Not used

MCP, A2A, daemon/rooms, skills, and Cortensor Portal were out of scope for
this small project; Portal is optional for qualification and we had no
access credentials. Nothing in the core path pushed us toward them.
