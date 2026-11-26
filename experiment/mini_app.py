"""Task 6: a small app built from the quickstart, used to test the step
"quickstart -> small working application" (H5).

"QuickRail Sahayak": a multilingual support assistant for a made-up train-ticket
booking service. The user types in English, Hindi, Hinglish, Tamil and so on. The bot
answers in the same language and uses only the FAQ below. It can also translate the
answer with Sarvam's Translate API, so the app touches a second API family.

Usage:
    python experiment/mini_app.py                 # interactive chat
    python experiment/mini_app.py --demo          # runs 4 scripted queries (for screenshots)
    python experiment/mini_app.py --translate ta-IN   # also show the answer translated to Tamil

Every call is logged to data/mini_app_runs.csv (latency, model, language, success).
While you build this, write down which docs pages you needed. That list is
evidence for H5.
"""
import argparse
import csv
import os
import time
from datetime import datetime
from pathlib import Path

from sarvamai import SarvamAI

LOG = Path(__file__).resolve().parent.parent / "data" / "mini_app_runs.csv"
MODEL = "sarvam-105b-conversations"  # quickstart default; see docs audit finding D1

FAQ = """
QuickRail FAQ (the only source of truth):
- Cancellation: free up to 24 hours before departure; 50% refund within 24 hours; no refund after departure.
- Refunds reach the original payment method in 5-7 working days.
- Tatkal tickets open at 10:00 (AC) and 11:00 (non-AC) one day before travel and are non-refundable.
- Changing the passenger name is not allowed; cancel and rebook instead.
- Support: help@quickrail.example, 8am-10pm IST.
"""

SYSTEM = (
    "You are QuickRail Sahayak, a customer-support assistant. Answer ONLY from the FAQ below. "
    "Reply in the same language and script the user wrote in (including Hinglish). "
    "If the FAQ does not cover the question, say so and give the support email. Keep answers under 80 words.\n"
    + FAQ
)

DEMO = [
    "How do I cancel my ticket and will I get money back?",
    "मेरा रिफंड कितने दिन में आएगा?",
    "bhai tatkal booking kitne baje khulti hai?",
    "என் டிக்கெட்டில் பெயரை மாற்ற முடியுமா?",
]


def log(row):
    new = not LOG.exists()
    LOG.parent.mkdir(exist_ok=True)
    with LOG.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(row))
        if new:
            w.writeheader()
        w.writerow(row)


def ask(client, history, query):
    history.append({"role": "user", "content": query})
    t0 = time.perf_counter()
    ok, err = True, ""
    try:
        resp = client.chat.completions(model=MODEL, messages=history, max_tokens=400)
        answer = resp.choices[0].message.content or "(empty content returned)"
    except Exception as e:  # record, don't hide
        ok, err, answer = False, f"{type(e).__name__}: {getattr(e, 'body', e)}", ""
    dt = round(time.perf_counter() - t0, 2)
    if ok:
        history.append({"role": "assistant", "content": answer})
    else:
        history.pop()
    log({"ts": datetime.now().isoformat(timespec="seconds"), "api": "chat", "model": MODEL,
         "query": query[:60], "ok": ok, "latency_s": dt, "error": str(err)[:200]})
    return answer, dt, err


def translate(client, text, target):
    t0 = time.perf_counter()
    try:
        r = client.text.translate(input=text[:900], source_language_code="auto",
                                  target_language_code=target, model="mayura:v1")
        out, ok, err = r.translated_text, True, ""
    except Exception as e:
        out, ok, err = "", False, f"{type(e).__name__}: {getattr(e, 'body', e)}"
    dt = round(time.perf_counter() - t0, 2)
    log({"ts": datetime.now().isoformat(timespec="seconds"), "api": "translate", "model": "mayura:v1",
         "query": text[:60], "ok": ok, "latency_s": dt, "error": str(err)[:200]})
    return out, dt, err


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--demo", action="store_true")
    ap.add_argument("--translate", metavar="LANG", help="e.g. hi-IN, ta-IN, bn-IN")
    a = ap.parse_args()

    client = SarvamAI()  # reads SARVAM_API_KEY; gives a clear error if it is missing
    history = [{"role": "system", "content": SYSTEM}]
    queries = DEMO if a.demo else iter(lambda: input("\nYou: ").strip(), "exit")
    print(f"QuickRail Sahayak ({MODEL}). Type 'exit' to quit." if not a.demo else "Demo run")
    for q in queries:
        if not q:
            continue
        if a.demo:
            print(f"\nYou: {q}")
            history = [history[0]]  # independent questions in demo mode
        ans, dt, err = ask(client, history, q)
        print(f"Bot ({dt}s): {ans}" if not err else f"ERROR ({dt}s): {err}")
        if a.translate and ans:
            tr, dt2, err2 = translate(client, ans, a.translate)
            print(f"  [{a.translate}, {dt2}s]: {tr}" if not err2 else f"  translate ERROR: {err2}")
    print(f"\nRun log -> {LOG}")


if __name__ == "__main__":
    main()
