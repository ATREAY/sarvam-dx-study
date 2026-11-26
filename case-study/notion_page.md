# Reducing Time-to-First-Success for Sarvam AI Developers

**A developer experience audit of Sarvam's Model APIs** · Independent product research · Atreay Kukanur · November 2026

> ⏳ Before publishing, replace every `___` with your real results (from `data/summary.md`), then delete this line.

---

## TL;DR

- **Question:** Can a first-time developer get from discovering Sarvam AI to a working API call, and then know what to build next?
- **Method:** desk audit of the docs and Python SDK (15 observations; 3 error paths reproduced in code) + ___ timed think-aloud sessions + Gemini API benchmark.
- **Result:** ___/___ participants reached a working call. Median time-to-first-success was **___ min**, against a documented claim of "< 5 min".
- **Biggest friction:** ___
- **Top recommendation:** fix error messages where developers actually see them, in the terminal (quickstart snippet + SDK), not only in the docs.

---

## 1. Why this study

Sarvam's quickstart promises a first API call in under 5 minutes. Time-to-first-success (TTFS) is the earliest activation metric in the developer funnel: **sign-up → API key → first successful call → repeat usage → paid usage**. Problems at this stage affect every later stage.

## 2. Research questions

| ID | Question |
|---|---|
| RQ1 Discoverability | How quickly can a new developer find the right API, model and getting-started guide? |
| RQ2 Comprehension | Can they tell the models and APIs apart without outside help? |
| RQ3 Integration | Can they create a key, set up the environment and make a call? |
| RQ4 Error recovery | When something fails, do they know why and how to fix it? |
| RQ5 Next step | After the first call, do they know what to build next? |

**Hypotheses (tested, not assumed):** H1 model choice causes friction · H2 key creation breaks the flow · H3 beginners struggle more · H4 error recovery blocks success · H5 no bridge from the quickstart to a real app.

## 3. Method

- **Desk audit (26 Nov 2026):** docs.sarvam.ai, `sarvamai` Python SDK v0.1.49, safe error probes (no account needed).
- **Moderated think-aloud tests:** P0 (self) + P1–P___ (___ beginner, ___ intermediate, ___ experienced). Task: *"Choose a model, set up the API and make your first successful request, starting from sarvam.ai."* No hints.
- **Measures:** TTFS, completion without help, errors before success, outside-help count, confidence (1–5), time per stage.
- **Benchmark:** the same task on the Google Gemini API.
- **Analysis:** affinity grouping by theme; priority = impact × frequency.
- **Limits:** small N, mostly students; exploratory. Findings show where to look, not how often it happens across all developers.

## 4. Developer journey

| Stage | Median min | What happened |
|---|---:|---|
| 1. Discover | ___ | ___ |
| 2. Choose model | ___ | ___ |
| 3. Account | ___ | ___ |
| 4. API key | ___ | ___ |
| 5. Setup | ___ | ___ |
| 6. First call | ___ | ___ |
| 7. Understand output | ___ | ___ |
| 8. Next step | ___ | ___ |

## 5. Results

| Metric | Result |
|---|---|
| Reached first successful call | ___ / ___ |
| Without researcher help | ___ / ___ |
| Median TTFS | ___ min |
| Median errors before success | ___ |
| Median outside-help uses | ___ |
| Median confidence after task | ___ / 5 |

## 6. Findings

### F1 · Error messages hide the fix at the moment of failure

*Reproduced in code. Session evidence: ___*

| What the developer does | What they see first | Problem |
|---|---|---|
| Runs the official snippet in a new terminal (env var lost) | `KeyError: 'SARVAM_API_KEY'` | The snippet's `os.environ[...]` skips the SDK's own clear "set SARVAM_API_KEY" message |
| Uses a wrong key | `ForbiddenError: headers: {'date': …` | The real message is buried at the end of an HTTP header dump; no link to the key dashboard |
| Uses an empty key vs a wrong key | Identical 403 | Can't tell "env var not loaded" from "wrong key" |
| Pastes the key with quotes or a space | `LocalProtocolError: Illegal header value` | The error never mentions the key, and it echoes the raw key value into logs |

- **Interpretation:** Sarvam's errors page is detailed and gives an action per error code. But developers meet the error in the terminal, where nothing points them to that page.
- **Opportunity:** fix it at the point of failure (Recommendation A).

### F2 · Choosing a chat model

The quickstart shows two chat model IDs (`sarvam-105b` and `sarvam-105b-conversations`) without explaining the difference. Token Factory lists 12 LLM IDs in three naming styles. Session evidence: ___

### F3 · ___

### ✅ What works well

- The quickstart has Python, JS and cURL tabs, plus env-var commands for each OS.
- The errors page gives a concrete recovery action per error code (e.g. "don't retry a 402").
- The SDK retries 429/5xx errors by default. Docs are machine-readable (llms.txt, MCP server).

### ❌ Hypotheses not supported

___

## 7. Benchmark: Gemini API

| | Sarvam AI | Gemini API |
|---|---|---|
| Claimed time | < 5 min | < 1 min |
| API key | Created manually in the dashboard | Created automatically for new users |
| Key in code | Passed explicitly from the environment | Read from the environment automatically |
| After the first call | Links to 8 other APIs | The same example continues: streaming → chat → multimodal |
| Measured TTFS (me) | ___ min | ___ min |
| Indian-language breadth | **22 languages across chat, speech and translation** | General |

## 8. Recommendations

| # | Change | Effort | Success metric |
|---|---|---|---|
| A | Quickstart uses `SarvamAI()`; the SDK error shows `status · code · message · fix link` first; the key is trimmed and checked when the client is created | Low | Share of new keys whose first request fails on auth; error-to-success recovery time |
| B | A one-line "Which chat model?" note beside the first snippet, plus a use-case picker on the models page | Low | Time to model choice; pages viewed before the first call |
| C | A tutorial that continues the first example: system prompt → multi-turn → reply in Hindi/Tamil → add Translate/TTS | Medium | Share of keys making a 2nd distinct request in 24h; share trying a 2nd API in 7 days |

## 9. Next, with access to product data

- Funnel: sign-up → key created → first successful call → day-2 activity → first payment
- Rate of `invalid_api_key_error` among each key's first 5 requests, to size F1
- An A/B test of quickstart snippet variants, measured on first-call success rate

---

**Code, data and protocol:** GitHub link ___ · Contact: [LinkedIn](https://www.linkedin.com/in/atreay-kukanur)
