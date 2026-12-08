#!/usr/bin/env python3
"""Generate per-scene narration WAVs with Piper (offline TTS).

Scene text is built from the REAL run artifacts (ledger.json) so the spoken
numbers match what actually happened.
"""
import json
import subprocess
from pathlib import Path

BASE = Path.home() / "workspace/cortensor-hackathon"
GNOME = Path.home() / "workspace/gnome-tavern/demo-video"
VOICE = GNOME / "voice/en_US-lessac-medium.onnx"
PIPER = GNOME / "venv/bin/piper"
OUT = BASE / "demo-video" / "audio"
OUT.mkdir(parents=True, exist_ok=True)

ledger = json.loads((BASE / "triage_state" / "ledger.json").read_text())
n = len(ledger)
order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
top = sorted(ledger, key=lambda r: (order[r["priority"]], r["issue_id"]))[0]
counts = {}
for r in ledger:
    counts[r["priority"]] = counts.get(r["priority"], 0) + 1
prio_phrase = ", ".join(f"{counts[p]} at {p}" for p in sorted(counts, key=lambda p: order[p]))

SEGMENTS = {
    "s1": ("Welcome to TriageDesk — a local-first issue-triage agent built with the "
           "OpenMinion zero point one Python SDK, for Cortensor Hackathon number five. "
           "It runs entirely on this machine against a local Qwen 2.5 three billion "
           "parameter model served by Ollama. No cloud, no credentials — and no issue "
           "data ever leaves the box."),
    "s2": ("Here is the workflow. The agent has three tools. list issues and read issue "
           "are declared read-only, so OpenMinion's action policy runs them freely. "
           "record triage is the single write tool — and it is policy-gated: before any "
           "write executes, the runtime stops and asks the host's approval callback. "
           "Reads are free; writes ask first."),
    "s3": (f"This is a real run, not a mock-up. The agent worked through all {n} sample "
           f"issues, and every single one was recorded exactly once in the ledger: "
           f"{prio_phrase}. Each write you see in the log passed through the approval "
           "callback — in this run, auto-approved with the yes flag. The digest on "
           "screen is rendered deterministically from that ledger."),
    "s4": (f"The highest priority item was {top['issue_id']}: {top['title']}. "
           f"The agent classified it as {top['category']}, priority {top['priority']}, "
           f"with the next action: {top['next_action']}"),
    "s5": ("Finally, the recall test — shown honestly, because it failed. In a "
           "brand-new process with the same session id, we asked the agent what it "
           "had triaged. It answered that no issues had been triaged yet — wrong, "
           "as the ledger proves. Session state persisted across processes, but the "
           "model's recall of its own work did not. In this architecture, the "
           "application's work log is the memory you can trust."),
    "s6": ("TriageDesk is open source under Apache two point zero. The repo includes "
           "fourteen model-free tests, a Building Blocks Tested report, and a What We "
           "Learned note with honest feedback for the OpenMinion team — including the "
           "rough edges we hit on CPU-only hardware. Thanks for watching."),
}

for name, text in SEGMENTS.items():
    out = OUT / f"{name}.wav"
    subprocess.run([str(PIPER), "-m", str(VOICE), "-f", str(out)],
                   input=text.encode(), check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("wrote", out)

(BASE / "demo-video" / "narration-script.md").write_text(
    "# TriageDesk — demo video narration script\n\n" +
    "\n\n".join(f"**{k.upper()}:** {v}" for k, v in SEGMENTS.items()) + "\n")
print("script saved")
