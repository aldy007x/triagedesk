# TriageDesk — demo video narration script

**S1:** Welcome to TriageDesk — a local-first issue-triage agent built with the OpenMinion zero point one Python SDK, for Cortensor Hackathon number five. It runs entirely on this machine against a local Qwen 2.5 three billion parameter model served by Ollama. No cloud, no credentials — and no issue data ever leaves the box.

**S2:** Here is the workflow. The agent has three tools. list issues and read issue are declared read-only, so OpenMinion's action policy runs them freely. record triage is the single write tool — and it is policy-gated: before any write executes, the runtime stops and asks the host's approval callback. Reads are free; writes ask first.

**S3:** This is a real run, not a mock-up. The agent worked through all 5 sample issues, and every single one was recorded exactly once in the ledger: 1 at P0, 1 at P2, 3 at P3. Each write you see in the log passed through the approval callback — in this run, auto-approved with the yes flag. The digest on screen is rendered deterministically from that ledger.

**S4:** The highest priority item was ISSUE-101: App crashes on launch after 2.4.0 update (Android 13). The agent classified it as bug, priority P0, with the next action: Record the triage decision for ISSUE-101 in the ledger.

**S5:** Finally, the recall test — shown honestly, because it failed. In a brand-new process with the same session id, we asked the agent what it had triaged. It answered that no issues had been triaged yet — wrong, as the ledger proves. Session state persisted across processes, but the model's recall of its own work did not. In this architecture, the application's work log is the memory you can trust.

**S6:** TriageDesk is open source under Apache two point zero. The repo includes fourteen model-free tests, a Building Blocks Tested report, and a What We Learned note with honest feedback for the OpenMinion team — including the rough edges we hit on CPU-only hardware. Thanks for watching.
