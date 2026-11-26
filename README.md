# Reducing Time-to-First-Success for Sarvam AI Developers

**A developer experience audit of [Sarvam AI](https://www.sarvam.ai)'s Model APIs.** An independent product-research case study.

> **Question:** When a developer tries Sarvam AI for the first time, how smoothly do they get from discovery to their first successful API call, and do they know what to build next?

| | |
|---|---|
| **Status** | ✅ Desk audit and error probes done (Nov 2026) · ⏳ Moderated usability sessions in progress |
| **Method** | Journey mapping · desk audit · reproducible error probes · think-aloud usability tests · Gemini API benchmark |
| **Primary metric** | Time-to-first-success (TTFS): from landing on sarvam.ai to a model reply printed in the terminal |
| **SDK tested** | `sarvamai` Python SDK v0.1.49, Python 3.13 |

---

## Key findings so far (desk audit + code probes)

*Leads to validate with participants, not yet conclusions about developers in general. Full log: [`data/observation_log.csv`](data/observation_log.csv) (15 observations).*

### 1. Error messages hide the fix at the moment of failure (reproduced in code)

| What a developer does | What they see first | Why it hurts |
|---|---|---|
| Runs the official quickstart in a new terminal (env var lost) | `KeyError: 'SARVAM_API_KEY'` | The snippet's `os.environ[...]` skips the SDK's own clear "set SARVAM_API_KEY" message |
| Uses a wrong key | `ForbiddenError: headers: {'date': …` | The real message is at the end of an HTTP header dump; no link to the key dashboard |
| Uses an empty key vs a wrong key | The same 403 | Can't tell "env var not loaded" from "wrong key" |
| Pastes the key with quotes or a space | `LocalProtocolError: Illegal header value` | Never mentions the key, and echoes the raw key value into logs |

Reproduce: `python experiment/error_probe.py` (probes 1–3 need no account).

### 2. Choosing a chat model takes guesswork
The quickstart shows two chat model IDs (`sarvam-105b`, `sarvam-105b-conversations`) and doesn't say how they differ. Token Factory lists 12 LLM IDs in three naming styles.

### 3. No bridge from "hello world" to a real app
The quickstart's *Next Steps* link to 8 other APIs, but none continues the chat example (system prompt, multi-turn, Indian-language replies).

### What works well
A short quickstart with Python/JS/cURL tabs and per-OS env-var commands; an errors page that gives a concrete recovery action per error code; SDK retries 429/5xx by default.

---

## Proposed changes (to be ranked once session data is in)

| # | Change | Effort | Metric |
|---|---|---|---|
| A | Quickstart uses `SarvamAI()`; SDK errors start with `status · code · message · fix link`; the key is trimmed and checked when the client is created | Low | Share of new keys whose first request fails on auth; error-to-success recovery time |
| B | A one-line "which chat model?" note beside the first snippet, plus a use-case picker | Low | Time to model choice; pages viewed before the first call |
| C | A continue-the-example tutorial: system prompt → multi-turn → reply in Hindi/Tamil → add Translate/TTS | Medium | Share of keys making a 2nd distinct request in 24h; share trying a 2nd API in 7 days |

---

## Repository layout

```
case-study/
  01_research_plan.md    research questions, hypotheses, usability protocol, interview guide
  02_desk_audit.md       desk audit: strengths, friction leads, evidence
  03_benchmark.md        Sarvam vs Google Gemini API onboarding
  04_report.md           final report (filled in after the sessions)
  notion_page.md         public write-up version
experiment/
  first_call.py          the official quickstart example, unchanged
  error_probe.py         safe, controlled error-recovery probes  -> data/error_probe_results.csv
  mini_app.py            "QuickRail Sahayak": multilingual support bot (Chat + Translate APIs)
tools/
  ttfs_timer.py          one-key session timer: stages, errors, outside help, confidence
  analyze.py             metrics + impact × frequency theme ranking -> data/summary.md
data/
  observation_log.csv    every observation: source, stage, theme, severity, evidence
  error_probe_results.csv
RUNBOOK.md               step-by-step guide to running the study
```

## Reproduce

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r experiment/requirements.txt
python experiment/error_probe.py            # probes 1-3 work without a key

export SARVAM_API_KEY="..."                 # from https://indus.sarvam.ai/key-management (never commit it)
python experiment/first_call.py
python experiment/error_probe.py            # + probes 4-6
python experiment/mini_app.py --demo --translate hi-IN

python tools/ttfs_timer.py P1 beginner      # during a usability session
python tools/analyze.py                     # -> data/summary.md
```

## Research ethics and limits
- Participants appear only as IDs (P1…P5). No API keys or personal data are stored in this repo.
- Small sample, exploratory study: findings show where friction may exist, not how widespread it is.
- Independent study; not affiliated with or endorsed by Sarvam AI. Docs and SDK reviewed as of 26 Nov 2026 and may have changed since.

---
*Author: [Atreay Kukanur](https://github.com/ATREAY) · [LinkedIn](https://www.linkedin.com/in/atreay-kukanur)*
