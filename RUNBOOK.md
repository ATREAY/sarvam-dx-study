# Study runbook (how to run the sessions)

**Reducing Time-to-First-Success for Sarvam AI Developers.** A developer experience audit of Sarvam's Model APIs.

## What's done vs what you must do
| Part | Status |
|---|---|
| Research plan, RQs, hypotheses, interview guide | ✅ `case-study/01_research_plan.md` |
| Desk audit of docs + SDK, 15 observations, 3 error paths reproduced in code | ✅ `case-study/02_desk_audit.md`, `data/observation_log.csv` |
| Gemini benchmark (doc comparison) | ✅ table · ⏳ your measured times |
| Scripts: official first call, error probes, mini app, session timer, analysis | ✅ `experiment/`, `tools/` |
| **Self-test P0 (you, timed, cold)** | ⏳ ~30 min |
| **Sessions P1-P5** | ⏳ 3-5 people × 30 min |
| Final report | ⏳ template ready: `case-study/04_report.md` |

## Step-by-step

### 1. Self-test (do this FIRST, before reading 02_desk_audit.md in detail)
Terminal A (timer):
```bash
cd ~/Placements/Off_Campus_Placement/companies/SarvamAI
python3 tools/ttfs_timer.py P0 self
```
Terminal B: open a browser at **sarvam.ai** and act like a new developer. Make a **fresh** venv when the docs tell you to install. That time counts.
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -U sarvamai
export SARVAM_API_KEY="..."     # never commit, never screenshot
python experiment/first_call.py # the official snippet, unchanged
```
Press `n` in the timer after each stage, and `e`/`h`/`s`/`o` for errors, outside help, hesitations and notes. Take screenshots into `data/screenshots/` (crop out the key).

### 2. Probes with your real key (2 min, a few tiny requests)
```bash
python experiment/error_probe.py   # adds probes 4-6: deprecated model, typo'd model, the other quickstart model ID
```
Add anything new to `data/observation_log.csv`.

### 3. Build the mini app (Task 6, ≤45 min), noting which docs pages you needed
```bash
python experiment/mini_app.py --demo --translate ta-IN
```

### 4. Gemini benchmark
`python3 tools/ttfs_timer.py P0-gemini self`, then follow aistudio.google.com/docs/get-started. Fill the measured rows in `case-study/03_benchmark.md`.

### 5. Participants P1-P5
Follow `case-study/01_research_plan.md` (task script, moderator rules, interview). Run the timer for each person. Afterwards, copy their errors and hesitations into `data/observation_log.csv` with `source=P1` etc., a `theme` (reuse the existing theme names where they fit) and `impact` 1-5.

### 6. Analyse, write, publish
```bash
python3 tools/analyze.py          # -> data/summary.md
```
Fill `case-study/04_report.md` from summary.md. Delete unsupported findings. Export to PDF (2 pages max) or a Notion page and link it from your resume.

## Ground rules
- Never put the API key in screenshots, notes or git. `.gitignore` covers `.env` and `.venv`.
- Desk observations (D1-D15) are leads, not findings, until a participant hits them.
- Report N honestly. "3 of 4 participants" is a strong claim; "developers struggle" is not.
