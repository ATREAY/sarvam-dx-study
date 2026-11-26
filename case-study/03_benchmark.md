# Benchmark: Sarvam AI vs Google Gemini API (first chat call)

Both docs read on 2026-11-26. Same task for both: *a text prompt in, a model reply printed out, in Python.*
Fill in the **Measured** rows after you run both yourself with `tools/ttfs_timer.py` (use IDs `P0` and `P0-gemini`).

| Dimension | Sarvam AI | Google Gemini API |
|---|---|---|
| Entry point | docs.sarvam.ai → Developer Quickstart | aistudio.google.com/docs/get-started |
| Claimed time | "< 5 min" (quickstart) / "in a minute" (home) | "under a minute" |
| Key creation | Manual, in the dashboard (indus.sarvam.ai/key-management); shown once | AI Studio **creates a project + key automatically** for new users |
| Free usage | ₹100 credit for verified users (on the pricing page, not the quickstart) | Free tier (check the current terms) |
| Install | `pip install -U sarvamai` | `pip install -U google-genai` |
| Env var | `SARVAM_API_KEY` | `GEMINI_API_KEY` |
| Key in code | `SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])` — fails with a bare KeyError if unset | `genai.Client()` — reads the env var implicitly |
| First call | `client.chat.completions(model=..., messages=[...])` → `response.choices[0].message.content` (OpenAI-like) | `client.interactions.create(model=..., input="...")` → `interaction.output_text` |
| Model choice on the quickstart | Two IDs shown with no explanation (D1) | One model; links to a "Choosing a model" guide |
| No-code playground | Dashboard playground (check during the test) | AI Studio, "Try in AI Studio" buttons on the model pages |
| What comes after the first call | 8 links to other capabilities | Steps continue the same example: streaming → multi-turn chat → multimodal → structured output → tools |
| Indian-language strength | Native: 22 Indian languages, speech + translation in one platform | General multilingual |
| **Measured TTFS (P0)** | ___ min | ___ min |
| **Measured errors before success** | ___ | ___ |
| **Confidence afterwards (1-5)** | ___ | ___ |

## What Sarvam could borrow (hypotheses to check against your measurements)
1. **Implicit env-var client** (`SarvamAI()`). The Sarvam SDK already supports it; only the quickstart snippet needs to change.
2. **A continuing tutorial:** the next steps build on the same chat example (system prompt → multi-turn → streaming → Indian-language reply) before branching to other APIs.
3. **A "Choosing a chat model" note** right next to the first snippet.

## Where Sarvam is ahead
Indian-language coverage across chat, STT, TTS and translation behind one key and one SDK. Gemini has no equivalent for, e.g., Hindi speech + Tamil TTS. Worth telling interviewers: *the onboarding should make that breadth feel like a strength, not a maze.*
