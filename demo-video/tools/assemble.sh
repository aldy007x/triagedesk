#!/usr/bin/env bash
set -euo pipefail
cd ~/workspace/cortensor-hackathon/demo-video
mkdir -p scenes
PAD=0.6

declare -A CAP=(
 [s1]="TriageDesk: an OpenMinion agent that triages issues locally — and never writes without approval."
 [s2]="Reads run freely. The single write tool is policy-gated: every record_triage went through the approval callback."
 [s3]="The actual output: every sample issue recorded exactly once in the ledger, digest rendered from it."
 [s4]="The top-priority issue from the real run, with the agent's own classification and next action."
 [s5]="Recall test, shown honestly: asked in a new process, the agent wrongly said nothing was triaged. The ledger is the reliable record."
 [s6]="TriageDesk — open source, Apache-2.0. Repo: github.com/aldy007x/triagedesk."
)

: > concat.txt
: > triagedesk-demo.srt
t=0
idx=0
for s in s1 s2 s3 s4 s5 s6; do
  idx=$((idx+1))
  dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 audio/$s.wav)
  scene=$(python3 -c "print(f'{$dur + $PAD:.3f}')")
  ffmpeg -v error -y -loop 1 -framerate 30 -i slides/$s.png -i audio/$s.wav \
    -filter_complex "[1:a]apad,atrim=0:$scene[a]" \
    -map 0:v -map "[a]" -t "$scene" -r 30 \
    -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p \
    -c:a aac -b:a 160k -ar 48000 scenes/$s.mp4
  echo "file 'scenes/$s.mp4'" >> concat.txt
  python3 - "$t" "$scene" "$idx" "${CAP[$s]}" >> triagedesk-demo.srt <<'PYEOF'
import sys
start, dur, idx, text = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4]
def ts(x):
    h = int(x // 3600); m = int((x % 3600) // 60); s = x % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")
print(f"{idx}\n{ts(start)} --> {ts(start + dur)}\n{text}\n")
PYEOF
  t=$(python3 -c "print($t + $scene)")
  echo "$s scene=${scene}s cumulative=${t}s"
done

ffmpeg -v error -y -f concat -safe 0 -i concat.txt -c copy triagedesk-demo.mp4
ffprobe -v error -show_entries format=duration,size -of default=noprint_wrappers=1 triagedesk-demo.mp4
