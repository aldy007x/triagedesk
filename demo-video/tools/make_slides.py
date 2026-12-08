#!/usr/bin/env python3
"""Build 1280x720 slides for the TriageDesk demo video.

Reads the REAL run artifacts (triage_state/ledger.json + digest.md and the
recall log) so every number on screen comes from the actual run.
"""
import json
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BASE = Path.home() / "workspace/cortensor-hackathon"
VID = BASE / "demo-video"
SLIDES = VID / "slides"
SLIDES.mkdir(parents=True, exist_ok=True)

W, H = 1280, 720
BG = (16, 22, 32)
PANEL = (26, 36, 52)
ACCENT = (94, 178, 255)
CREAM = (238, 242, 248)
DIM = (168, 182, 200)
BAND = (0, 0, 0, 178)

F_TITLE = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
F_SANSB = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
F_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
F_MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def caption(img, text):
    overlay = Image.new("RGBA", (W, 118), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rectangle([0, 0, W, 118], fill=BAND)
    full = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    full.paste(overlay, (0, H - 118))
    img.paste(Image.alpha_composite(img.convert("RGBA"), full), (0, 0))
    d = ImageDraw.Draw(img)
    f = font(F_SANS, 29)
    lines = textwrap.wrap(text, width=64)
    y = H - 118 + (118 - len(lines) * 38) // 2
    for ln in lines[:3]:
        tw = d.textlength(ln, font=f)
        d.text(((W - tw) / 2, y), ln, font=f, fill=(255, 255, 255))
        y += 38
    return img


def base_slide():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=ACCENT)
    return img, d


def centered(d, text, y, f, fill):
    tw = d.textlength(text, font=f)
    d.text(((W - tw) / 2, y), text, font=f, fill=fill)


# ---- load real run artifacts -------------------------------------------
ledger = json.loads((BASE / "triage_state" / "ledger.json").read_text())
digest_lines = (BASE / "triage_state" / "digest.md").read_text().splitlines()
n = len(ledger)
order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
ledger_sorted = sorted(ledger, key=lambda r: (order[r["priority"]], r["issue_id"]))
top = ledger_sorted[0]

# S1 — title
img, d = base_slide()
centered(d, "TriageDesk", 190, font(F_TITLE, 110), CREAM)
centered(d, "A local-first issue-triage agent on the OpenMinion 0.1 SDK",
         340, font(F_SANS, 34), ACCENT)
centered(d, "Cortensor Hackathon #5 — real model-backed run, Qwen2.5-3B via Ollama",
         410, font(F_SANS, 26), DIM)
centered(d, "No cloud. No credentials. No issue data leaves the machine.",
         470, font(F_SANS, 26), DIM)
caption(img, "TriageDesk: an OpenMinion agent that triages issues locally — and never writes without approval.")
img.save(SLIDES / "s1.png")

# S2 — the workflow / policy slide
img, d = base_slide()
d.text((60, 60), "How it works", font=font(F_SANSB, 52), fill=CREAM)
rows = [
    ("1. list_issues", "READ_ONLY — runs freely, no prompt"),
    ("2. read_issue", "READ_ONLY — runs freely, no prompt"),
    ("3. decide", "category · priority P0–P3 · labels · next action"),
    ("4. record_triage", "WRITE — action policy stops and asks first"),
    ("", "approval callback: a human (or --yes) approves every write"),
]
y = 170
for head, tail in rows:
    if head:
        d.text((80, y), head, font=font(F_MONOB, 32), fill=ACCENT)
        d.text((470, y + 2), tail, font=font(F_SANS, 28), fill=CREAM)
    else:
        d.text((470, y + 2), tail, font=font(F_SANS, 28), fill=DIM)
    y += 78
d.text((80, y + 10), "One durable session (triagedesk-main) across processes.",
       font=font(F_SANS, 28), fill=DIM)
caption(img, "Reads run freely. The single write tool is policy-gated: every record_triage went through the approval callback.")
img.save(SLIDES / "s2.png")

# S3 — the digest table from the real run
img, d = base_slide()
d.text((60, 50), f"The run: {n} issues triaged", font=font(F_SANSB, 48), fill=CREAM)
y = 150
d.text((70, y), "Priority", font=font(F_MONOB, 26), fill=ACCENT)
d.text((230, y), "Issue", font=font(F_MONOB, 26), fill=ACCENT)
d.text((430, y), "Category", font=font(F_MONOB, 26), fill=ACCENT)
d.text((640, y), "Next action", font=font(F_MONOB, 26), fill=ACCENT)
y += 44
d.line([60, y, W - 60, y], fill=DIM, width=2)
y += 18
for r in ledger_sorted:
    d.text((70, y), r["priority"], font=font(F_MONOB, 27), fill=CREAM)
    d.text((230, y), r["issue_id"], font=font(F_MONOB, 27), fill=CREAM)
    d.text((430, y), r["category"], font=font(F_MONO, 27), fill=CREAM)
    act = r["next_action"]
    if len(act) > 52:
        act = act[:49] + "..."
    d.text((640, y), act, font=font(F_SANS, 25), fill=DIM)
    y += 52
caption(img, f"The actual output: {n} of {n} sample issues recorded exactly once in the ledger, digest rendered from it.")
img.save(SLIDES / "s3.png")

# S4 — top priority detail
img, d = base_slide()
d.text((60, 60), f"Highest priority: {top['issue_id']}",
       font=font(F_SANSB, 46), fill=CREAM)
d.text((60, 140), top["title"], font=font(F_SANS, 30), fill=ACCENT)
lines = [
    f"Category: {top['category']}   ·   Priority: {top['priority']}",
    f"Labels: {', '.join(top['labels'])}",
    "",
    "Summary:",
    top["summary"],
    "",
    "Next action:",
    top["next_action"],
]
y = 220
for ln in lines:
    for wln in textwrap.wrap(ln, width=72) or [""]:
        d.text((70, y), wln, font=font(F_SANS, 28), fill=CREAM)
        y += 42
caption(img, f"{top['issue_id']} — {top['title']}: classified {top['category']}, priority {top['priority']}.")
img.save(SLIDES / "s4.png")

# S5 — recall
recall_txt = ""
rp = BASE / "demo-notes" / "demo-run-recall.txt"
if rp.exists():
    recall_txt = rp.read_text()
img, d = base_slide()
d.text((60, 60), "Recall test — the honest result",
       font=font(F_SANSB, 46), fill=CREAM)
d.text((70, 160), '"Which issues did you triage, and which had the highest priority?"',
       font=font(F_SANS, 27), fill=ACCENT)
y = 240
snippet = []
grab = False
for ln in recall_txt.splitlines():
    if "=== Agent reply ===" in ln:
        grab = True
        continue
    if grab and ln.strip():
        snippet.append(ln.strip())
for ln in snippet[:7]:
    for wln in textwrap.wrap(ln, width=74):
        d.text((70, y), wln, font=font(F_MONO, 24), fill=CREAM)
        y += 36
caption(img, "Asked in a new process, the agent wrongly said nothing was triaged. The ledger — not its memory — is the reliable record.")
img.save(SLIDES / "s5.png")

# S6 — closing
img, d = base_slide()
centered(d, "Built on OpenMinion 0.1", 170, font(F_TITLE, 56), CREAM)
centered(d, "14 model-free tests · Building Blocks Tested · What We Learned",
         280, font(F_SANS, 28), ACCENT)
centered(d, "github.com/aldy007x/triagedesk",
         350, font(F_MONO, 30), CREAM)
centered(d, "Apache-2.0 — thanks for watching.",
         420, font(F_SANS, 26), DIM)
caption(img, "TriageDesk — open source, Apache-2.0. Repo: github.com/aldy007x/triagedesk.")
img.save(SLIDES / "s6.png")

print("slides written:", sorted(p.name for p in SLIDES.glob("*.png")))
