# Desk Audit: Sarvam Developer Docs and SDK (2026-11-26)

**What this is:** a review of the public docs and the `sarvamai` Python SDK (v0.1.49), plus safe error tests that need no account. **What this is not:** evidence about real developers. Each item below is a *lead* for the usability tests. Items marked **Verified** were reproduced by running code. The others come from reading the docs.

Raw rows: `data/observation_log.csv` (IDs D1-D15). Probe output: `data/error_probe_results.csv`.

## The onboarding path as published
`sarvam.ai` → `docs.sarvam.ai` ("Get started") → Developer Quickstart → create key at `indus.sarvam.ai/key-management` → `export SARVAM_API_KEY=...` → `pip install -U sarvamai` → 10-line chat example (`client.chat.completions(model="sarvam-105b-conversations", ...)`).

Claimed time: "**< 5 minutes**" on the quickstart and "**in a minute**" on the docs home page (D8). These are the benchmarks the measured TTFS is compared against.

## Strengths (don't redesign these)
- **Short, complete quickstart:** Python, JS and cURL tabs; env-var commands for macOS/Linux and Windows; Python/Node versions stated upfront.
- **Errors page with an action per code** (D14). For example, 402 says *add credits, retry once, don't put in backoff*; 429 separates account limits, model saturation and seat budget. This is better than many API docs.
- **SDK retries 429/5xx by default**, and `SarvamAI()` with no key gives a clear error message.
- **Machine-readable docs** (`llms.txt`, an MCP server, `openapi.json`) help developers who use AI coding tools.

## Friction leads

### A. Model selection (H1)
**Observation (D1):** the quickstart shows `sarvam-105b` in its "Try an API" tab and `sarvam-105b-conversations` in "Make your first call". Neither place says how they differ.
**Interpretation:** a developer who reads both may stop to work out which one they're "supposed" to use.
**Opportunity:** one line next to the snippet: *"Use `-conversations` for chat apps (32K context); use `sarvam-105b` for long-context or reasoning (128K)."*

**Observation (D2, D3):** 12 Token Factory LLM IDs, and three model-ID formats (`saaras:v4`, `sarvam-105b`, `glm5.3`).
**To validate:** do participants open several model pages before choosing? Do they mistype IDs?

### B. Error recovery (H3, H4): the strongest desk evidence, all **Verified**
| # | What a developer does | What they see first | Problem |
|---|---|---|---|
| D4 | Runs the official snippet in a new terminal (export lost) | `KeyError: 'SARVAM_API_KEY'` | The snippet uses `os.environ[...]`, which skips the SDK's own clear "set SARVAM_API_KEY" message |
| D5 | Uses a wrong or revoked key | `ForbiddenError: headers: {'date': ..., 'content-type': ...` | The useful message ("Invalid or missing authentication credentials") is at the end of a header dump; no link to the key dashboard |
| D6 | Uses an empty key vs a wrong key | Same 403 for both | Can't tell "env var not loaded" from "wrong key"; the docs show "Invalid API key" but the API returns a different message |
| D15 | Pastes the key with quotes or a space | `LocalProtocolError: Illegal header value b' "…" '` | The request never reaches Sarvam; nothing mentions the key, and the raw key value is echoed into the error and logs |

**Interpretation:** the docs explain errors well, but the developer sees the error in the terminal, not in the docs. The weak point is the moment of failure.
**Opportunity (low effort, owned by the SDK team):**
1. Quickstart: `SarvamAI()` (reads the env var, friendly error) instead of `os.environ["SARVAM_API_KEY"]`.
2. SDK: make `str(ApiError)` start with `status + code + message`, and put headers last.
3. SDK: `.strip()` and validate the key format at client creation; never echo the key.
4. API: return 403 messages that include a link, e.g. `"... Check or create a key: https://indus.sarvam.ai/key-management"`.

### C. Breadth vs complexity (Sarvam-specific theme)
**Observation (D9):** the docs home page has 7 "Explore the platform" entry points, 8 API categories, plus Voice Agents, Cowork, Coding Agents and Content Studio.
**To validate:** how long does a participant who only wants *chat* take to reach the quickstart? Post-task Q8 tests moving across API families.

### D. Next step after first success (H5)
**Observation (D10):** "Next Steps" links to 8 *other capabilities* + Cookbook + Discord. Nothing continues the *chat* example (system prompt, multi-turn, streaming, Indian-language reply).
**To validate:** building `experiment/mini_app.py`, record which pages were needed and how long it took.

### E. Lower-priority consistency issues
`/v1` vs `/v2` chat paths (D11); 401 for Document AI vs 403 elsewhere (D12); two chat entry points in the SDK, `client.chat` and `client.chat_completion` (D13); ₹100 free credit not mentioned on the quickstart (D7).
