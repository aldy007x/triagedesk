#!/usr/bin/env bash
# Drive the TriageDesk demo in batched turns (same durable session).
# Each turn is a separate process; the ledger persists records per issue,
# so a killed turn loses at most the in-flight issue.
cd ~/workspace/cortensor-hackathon
export NO_PROXY=localhost,127.0.0.1 no_proxy=localhost,127.0.0.1
export TRIAGEDESK_TURN_TIMEOUT=3600 TRIAGEDESK_RECALL_TIMEOUT=1800
LOG=demo-notes/demo-run-triage.txt
curl -s http://127.0.0.1:11434/api/generate -d '{"model":"qwen2.5:3b","prompt":"OK","stream":false,"options":{"num_predict":3}}' -o /dev/null
echo "=== batch turn 1 (limit 2) $(date -u +%H:%M:%S) ===" >> "$LOG"
.venv/bin/python -u run_demo.py --yes --limit 2 >> "$LOG" 2>&1
echo "=== batch turn 2 (limit 2) $(date -u +%H:%M:%S) ===" >> "$LOG"
.venv/bin/python -u run_demo.py --yes --limit 2 >> "$LOG" 2>&1
echo "=== batch turn 3 (limit 2) $(date -u +%H:%M:%S) ===" >> "$LOG"
.venv/bin/python -u run_demo.py --yes --limit 2 >> "$LOG" 2>&1
echo "=== ALL BATCH TURNS DONE $(date -u +%H:%M:%S) ===" >> "$LOG"
