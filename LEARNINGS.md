# What We Learned

Actionable feedback from building TriageDesk on OpenMinion 0.1.25
(see [BUILDING_BLOCKS.md](BUILDING_BLOCKS.md) for the evidence table).

## What worked well

- **The permission model is the standout feature.** Declaring intent on the
  tool (`min_scope="READ_ONLY"` vs. a plain write tool) and letting the
  action policy + approval callback enforce it made "the agent can read
  anything but must ask before it writes" a five-line host concern instead
  of a framework fight. This is the pattern agent apps actually need.
- **Local-first is real.** Config, sessions, and state all live in one
  inspectable directory; two separate processes shared a session with no
  daemon babysitting. For a triage tool that runs on a maintainer's laptop,
  that is exactly right.
- **The provider catalog is genuinely good DX.** `setup --list-providers
  --json` answered "what can I run and what does it need?" in one call,
  including which providers need no credential (Ollama) — that is how we
  picked the offline path in minutes.

## What we would change

1. **Make the fast install path the documented path.** `uv` installed the
   tree ~3× faster than pip on a throttled connection, and pip's silence
   made it look broken. A one-line "slow network? use uv" note in the
   README would save first-time builders a long stall.
2. **Size the defaults to the machine.** An 8B default model + 60 s timeout
   is a poor first run on CPU-only hardware. Detect RAM/CPU at
   `config init` time, or default Ollama to a 3B model and say why.
3. **Explain doctor findings in place.** A fresh-config doctor run should
   not surface an identity-bundle error without saying who needs to care.
   Every finding id deserves a one-line "what to do / safe to ignore when".
4. **Document the SDK's configuration resolution.** Profile naming
   (`openminion`), `config_path` vs. `OPENMINION_HOME`, and when `agent_id`
   is required are currently source-reading exercises.
5. **Document that `@tool` functions stay callable.** It makes the tool
   layer testable without a model — a pattern worth blessing officially,
   ideally with a short "testing your tools" docs page.
6. **Trim or layer the generated config.** ~300 lines is a lot to hand a
   new user when only a handful of fields matter on day one.

## Product thought

The gap TriageDesk had to fill itself was *idempotency across runs*: the
runtime gives durable sessions, but "which business objects are already
done?" is application state, so we kept our own ledger and made
`list_issues` ledger-aware. A tiny built-in "work log" primitive —
append-only, tool-addressable, per-agent — would remove that boilerplate
from a whole class of batch agents like this one.
