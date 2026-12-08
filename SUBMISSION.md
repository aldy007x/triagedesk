# Submission pack — Cortensor Hackathon #5

**Status: READY TO SUBMIT (pending demo video + final click by Aldiyawan).**
Deadline: **19 Dec 2026, 14:59 WIB** (DoraHacks event 2418).
Registered as: musa0611. Project repo: https://github.com/aldy007x/triagedesk

## DoraHacks BUIDL fields (draft)

- **Name:** TriageDesk
- **Tagline:** Local-first issue triage agent on the OpenMinion 0.1 SDK —
  reads, classifies, prioritizes, and records, but never writes without
  approval.
- **Description:**
  TriageDesk is a small, working agent built with the OpenMinion 0.1 Python
  SDK. It works through a folder of Markdown issue reports and, for each
  one, decides a category (bug / feature / question / docs / other), a
  priority (P0–P3), labels, a one-line summary, and a concrete next action,
  then records the decision in a ledger and renders a digest. It runs
  entirely on a local model via Ollama — no issue data leaves the machine.

  The project deliberately exercises the OpenMinion building blocks a real
  batch agent needs: custom tools with declared scopes (read-only tools run
  freely; the single write tool is gated by the action policy and an
  approval callback), a durable session that persists across processes,
  and diagnostics. A second run only processes new issues, and a recall
  mode shows the same session answering what it triaged earlier.

  Includes 14 model-free tests, a Building Blocks Tested report, and a
  What We Learned note with actionable feedback for the OpenMinion team.
- **Tech stack:** Python 3.12, OpenMinion 0.1.25, Ollama (Qwen2.5-3B local
  model; any OpenMinion provider works), pytest.
- **Repo:** https://github.com/aldy007x/triagedesk
- **Demo video:** TODO — record a 1–5 minute capture of
  `.venv/bin/python run_demo.py --yes` followed by `--recall`
  (needs Aldiyawan; see checklist).

## Hackathon-repo PR

The brief also asks for a PR linking the project to the dedicated
Hackathon #5 repository. As of 8 Dec 2026 the Cortensor docs page still
says that repository's URL "will be added before kickoff" and the DoraHacks
page does not name it. **Action for parent:** check the DoraHacks event
page / Cortensor Discord for the submission-repo URL at submit time; if it
exists, open the PR from a fork with a README link to the repo above plus
BUILDING_BLOCKS.md and LEARNINGS.md.

## Pre-submit checklist

- [x] Public repo with README (setup + run instructions)
- [x] OpenMinion SDK workflow explained (README "How the SDK workflow fits
      together")
- [x] One working example (sample_issues + run_demo.py)
- [x] Real model-backed run captured (terminal log in repo history /
      demo-notes; re-run at submit time to refresh)
- [x] Building Blocks Tested note (BUILDING_BLOCKS.md)
- [x] What We Learned note (LEARNINGS.md)
- [x] Tests pass (14/14, no model needed)
- [ ] Demo video, 1–5 minutes (Aldiyawan records or approves a capture)
- [ ] BUIDL submitted on DoraHacks before 19 Dec 2026 14:59 WIB
- [ ] Hackathon-repo PR opened (if the repo URL has been published)
- [ ] Optional per brief: fork + star github.com/openminion/openminion
      from the aldy007x account
