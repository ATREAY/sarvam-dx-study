# Reducing Time-to-First-Success for Sarvam AI Developers
**A Developer Experience Audit of Sarvam's Model APIs** · Independent product research case study · Atreay Kukanur · <Month 2026>

> **Status: DRAFT.** Fill every `___` from `data/summary.md` after the sessions. Delete any finding the tests don't support, and say so in section 6. Don't publish until then.

---

## 1. Summary (write last, 4 lines)
I studied how first-time developers get from discovering Sarvam AI to their first successful API call, using a desk audit of the docs and SDK, ___ moderated think-aloud sessions, and a benchmark against the Google Gemini API. ___/___ participants reached a working call; median time-to-first-success was ___ min, against a documented claim of "< 5 min". The biggest friction was ___, followed by ___. I propose three changes, mostly low-effort docs/SDK fixes, each with a success metric.

## 2. Goal and method
- **Question:** How well does onboarding take a first-time developer from discovery to a working Model API call, and on to what's next?
- **Participants:** P0 (me, self-test) + P1-P___ (___ beginner, ___ intermediate, ___ experienced). Recruited from classmates and hackathon contacts; none had used Sarvam before.
- **Task:** "Choose a model, set up the API, make your first successful request", starting at sarvam.ai, in Python, thinking aloud.
- **Measures:** TTFS, completion without help, errors before success, outside-help count, confidence 1-5, time per stage.
- **Also:** desk audit (15 observations, 3 error paths reproduced in code) · Gemini benchmark.
- **Limits:** small N, exploratory; participants were mostly students. Findings show where to look, not how often across all developers.

## 3. Developer journey and where time went
| Stage | Median min | Main friction seen | Emotion (from think-aloud) |
|---|---:|---|---|
| 1 Discover | ___ | ___ | ___ |
| 2 Choose model | ___ | ___ | ___ |
| 3 Account | ___ | ___ | ___ |
| 4 API key | ___ | ___ | ___ |
| 5 Setup | ___ | ___ | ___ |
| 6 First call | ___ | ___ | ___ |
| 7 Understand output | ___ | ___ | ___ |
| 8 Next step | ___ | ___ | ___ |

*(Optional: turn this into a funnel or journey chart — participants reaching each stage.)*

## 4. Metrics
*(paste the "Usability metrics" table from data/summary.md)*

## 5. Findings (observation → interpretation → opportunity)
Keep only themes with session evidence. Rank by the priority table in data/summary.md.

**F1. ___ (priority ___ = impact ___ × frequency ___)**
- *Observation:* ___ of ___ participants ___ . Quote: "___" (P_)
- *Interpretation:* ___
- *Opportunity:* ___

**F2. Error messages hide the fix at the moment of failure** *(candidate, backed by desk evidence D4/D5/D15; keep only if sessions confirm)*
- *Observation:* The official snippet raises a bare `KeyError` when the env var isn't loaded. An invalid key produces a `ForbiddenError` whose first visible text is an HTTP header dump. A key pasted with quotes fails inside the HTTP library with "Illegal header value", which never mentions the key and echoes it into the logs. In sessions: ___ .
- *Interpretation:* The errors page explains each case well, but developers meet the error in the terminal, where nothing points them to it.
- *Opportunity:* Recommendation C below.

**F3. ___**

**What worked well:** ___ (e.g. the quickstart's per-OS env-var commands; the errors page)

**Hypotheses not supported:** ___ (e.g. "H2 rejected: key creation took a median of ___ min with no errors")

## 6. Hypotheses scorecard
| Hypothesis | Verdict | Evidence |
|---|---|---|
| H1 Model selection friction | Supported / Partly / Not supported | ___ |
| H2 Account/key interrupts flow | ___ | ___ |
| H3 Beginners struggle more | ___ | ___ |
| H4 Error recovery blocks success | ___ | ___ |
| H5 No bridge to a real app | ___ | ___ |

## 7. Benchmark: Gemini API
*(3-row excerpt from 03_benchmark.md: TTFS, errors, the one pattern worth borrowing)*

## 8. Recommendations (top 3 only)
| # | Change | Fixes | Effort | Metric to track |
|---|---|---|---|---|
| A | **Quickstart + SDK error fixes:** use `SarvamAI()` in the snippet; put `status · code · message · fix link` first in `str(ApiError)`; strip and validate the key at client creation | F2 | Low | Error → success recovery time; % of first calls that fail on auth; support tickets tagged "403" |
| B | **"Which chat model?" line** next to the first snippet (`sarvam-105b-conversations` vs `sarvam-105b`), plus a use-case picker on the models page | F1 / H1 | Low | Time to model choice; pages viewed before the first call |
| C | **Continue-the-example tutorial:** after the first call → system prompt → multi-turn → reply in Hindi/Tamil → add Translate or TTS | H5 | Medium | % of new keys making a 2nd *distinct* request in 24h; % trying a 2nd API family in 7 days |

*(Replace with the three supported by your data.)*

## 9. What I'd do next with access to product data
- Funnel from sign-up → key created → first 2xx → 2nd day active → first payment, to see where developers *actually* drop off (my sample only shows *why* some might).
- Rate of `invalid_api_key_error` among each key's first 5 requests, to size F2.
- An A/B test of quickstart snippet variants measured on first-call success rate.

## Appendix
- Observation log (all rows): `data/observation_log.csv` · Error probes: `data/error_probe_results.csv`
- Mini app built during the study: `experiment/mini_app.py` (multilingual support bot, chat + translate)
- Research plan and interview guide: `01_research_plan.md`
