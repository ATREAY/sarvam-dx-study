# Research Plan: Reducing Time-to-First-Success for Sarvam AI Developers

*Written before testing. Changes made during the study are logged at the bottom.*

## Main research question
How well does Sarvam AI's developer onboarding help a first-time developer integrate and use its Model APIs?

## Supporting questions
| ID | Area | Question | Measured by |
|---|---|---|---|
| RQ1 | Discoverability | How quickly can a new developer find the right API, model and getting-started guide? | Minutes in stages 1-2, pages visited |
| RQ2 | Comprehension | Can they tell the models and APIs apart without outside help? | Model chosen + reason, outside-help count, hesitations |
| RQ3 | Integration | Can they create a key, set up the environment and run a call? | First success (Y/N), TTFS, errors |
| RQ4 | Error recovery | When something fails, do they know why and how to fix it? | Recovery time, recovered without help (Y/N) |
| RQ5 | Post-success | Do they know what to build next? | Stage 8 behaviour, confidence 1-5 |

## Hypotheses (to test, not to prove)
| ID | Hypothesis | Prior evidence (desk review, see 02) | What would disprove it |
|---|---|---|---|
| H1 | Model selection causes decision friction | Two chat model IDs on the quickstart (D1); 12 LLM IDs (D2) | Participants pick a chat model in under 2 minutes without hesitating |
| H2 | Account and key creation break the flow | Not yet observed | Stages 3-4 are short, with no errors |
| H3 | The copy-paste quickstart works for experienced devs but is harder for beginners | Bare KeyError if the env var is missing (D4) | Beginners succeed first try, with similar TTFS |
| H4 | Error recovery is a major cause of failed first calls | 403 text buried under headers (D5); malformed key gives an unrelated error (D15) | Errors are rare, or fixed fast without help |
| H5 | Devs succeed but don't know how to turn the call into an app | Next Steps doesn't continue the chat example (D10) | Participants find multi-turn or system-prompt examples within 5 minutes |

## Method
1. **Desk review** (done 2026-11-26): docs pages, the SDK surface, and safe error probes. Output: [02_desk_audit.md](02_desk_audit.md)
2. **Self-test (P0)**: I go through the scenario cold, timed with `tools/ttfs_timer.py`.
3. **Moderated think-aloud tests (P1-P5)**: 2 beginners, 1-2 intermediate, 1 experienced AI developer. In person or on Google Meet with screen share.
4. **Competitor benchmark**: Google Gemini API, the same task timed the same way. Output: [03_benchmark.md](03_benchmark.md)
5. **Synthesis**: affinity grouping by theme in `data/observation_log.csv`, priority = impact × frequency (`tools/analyze.py`)

## Participant task (read this out exactly; don't add hints)
> Imagine you are building a small AI application and have decided to try Sarvam AI. You need to choose a suitable model, set up the API and make your first successful request that returns a response. Start from the Sarvam website (sarvam.ai) and work the way you normally would. Please think aloud as you go. I can't help unless you are completely stuck.

**Success** = a model-generated reply printed in their terminal. Use Python. Any editor.

## Moderator rules
- Don't point to where things are. If they're stuck for 3+ minutes, ask "What would you normally do now?" Only help directly if they're fully blocked, and log it as researcher help.
- When there's a choice, ask "Why that one?", in the moment and briefly.
- **Secrets**: ask them to hide the API key on screen. If recording, get consent first and pause recording while the key is visible. Never store keys in notes.
- Each participant uses their own Sarvam account (₹100 free signup credit per the pricing page, so no cost to them).
- Stop stage 8 after about 5 minutes.

## Post-task interview (after the task, not during)
1. What was the most confusing part?
2. Was there a step where you didn't know what to do next?
3. What did you expect to happen that didn't?
4. Did you use anything outside Sarvam's docs? For what?
5. Which part of the docs helped most?
6. If you could change one thing first, what would it be?
7. Would you be comfortable building a real application with this API? Why or why not? (confidence 1-5)
8. *(Sarvam-specific)* If you now needed speech-to-text in Hindi, where would you go? (tests breadth-vs-complexity navigation)

## Recruitment
WhatsApp / Discord message to classmates and hackathon contacts:
> Hi! I'm doing a 30-min independent study on how developers get started with an AI API. You'd try the API while thinking aloud. I'm testing the product, not you. No prep needed, just a laptop with Python. Free in the next few days?

Screener: (a) Have you called any REST API from code? (b) Have you used an LLM API (OpenAI, Gemini, etc.)? (c) Have you used Sarvam before? → exclude anyone who has used Sarvam's API.

## Ethics and limits
- Participant IDs only (P1…P5). No names in the report.
- N=1 to 6, so this is exploratory. Findings show *where* to look, not how often it happens across all Sarvam developers.
- I wrote the hypotheses, which creates a risk of confirmation bias. The task script is fixed and doesn't mention any hypothesis, and observations are logged before interpretation.

## Changes during the study
- 2026-11-26: Added probe 3 (malformed key) after noticing that copy-paste whitespace is a common slip. It produced finding D15.
