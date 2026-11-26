"""Section 10: safe, controlled error-recovery tests.

Each probe sends one deliberately wrong request and records:
  - the HTTP status and error code returned
  - the first line a developer would see in a traceback (what they read first)
  - whether the message says how to fix the problem

Cost: probes 1-3 fail at auth or validation, so they should use no credits. Probes 4-6
use a valid key and send at most a few tiny requests. Your key is never printed.

Usage:
    export SARVAM_API_KEY=...        # needed for probes 4-6 only
    python experiment/error_probe.py
Output: printed table + data/error_probe_results.csv
"""
import csv
import os
import time
from pathlib import Path

from sarvamai import SarvamAI

OUT = Path(__file__).resolve().parent.parent / "data" / "error_probe_results.csv"
MSG = [{"role": "user", "content": "Say hi in Hindi."}]
REAL_KEY = os.environ.get("SARVAM_API_KEY")


def first_visible_line(exc: Exception) -> str:
    """What a developer sees at the bottom of the traceback: 'ExcType: <first 120 chars>'."""
    return f"{type(exc).__name__}: {str(exc)[:120]}".replace("\n", " ")


def run(name, fn, hypothesis):
    t0 = time.perf_counter()
    row = {"probe": name, "hypothesis": hypothesis}
    try:
        res = fn()
        row.update(status="OK", error_code="", message=str(res)[:150].replace("\n", " "))
    except Exception as e:  # noqa: BLE001 - we want to see every failure shape
        body = getattr(e, "body", None)
        err = body.get("error", {}) if isinstance(body, dict) else {}
        row.update(
            status=getattr(e, "status_code", None) or type(e).__name__,
            error_code=err.get("code", ""),
            message=err.get("message", str(body or e))[:150],
            first_visible_line=first_visible_line(e),
        )
    row["latency_s"] = round(time.perf_counter() - t0, 2)
    print(f"\n[{name}]\n  status={row['status']}  code={row['error_code']}\n  message={row['message']}")
    if row.get("first_visible_line"):
        print(f"  dev sees first: {row['first_visible_line']}")
    return row


def chat(key, **kw):
    params = {"model": "sarvam-105b-conversations", "messages": MSG, "max_tokens": 50}
    params.update(kw)
    return SarvamAI(api_subscription_key=key).chat.completions(**params).choices[0].message.content


probes = [
    ("1 env var not set (official snippet line)",
     lambda: {k: v for k, v in os.environ.items() if k != "SARVAM_API_KEY"}["SARVAM_API_KEY"],
     "H4: does the beginner see a helpful message or a bare KeyError?"),
    ("2 invalid key",
     lambda: chat("invalid-key-for-testing"),
     "H4: is 403 explained with a recovery step?"),
    ("3 key with stray whitespace/quotes (copy-paste slip)",
     # Always a FAKE key: this error echoes the header value, so a real key would be printed.
     lambda: chat(' "fake-key-with-quotes" '),
     "H2/H4: common copy-paste mistake; does the error hint at it?"),
]
if REAL_KEY:
    probes += [
        ("4 deprecated model sarvam-m", lambda: chat(REAL_KEY, model="sarvam-m"),
         "H1: does a deprecated model say what to use instead?"),
        ("5 typo in model id", lambda: chat(REAL_KEY, model="sarvam-105"),
         "H1/H4: does the error list valid models?"),
        ("6 the OTHER model id on the quickstart page (sarvam-105b)", lambda: chat(REAL_KEY, model="sarvam-105b"),
         "H1: both ids appear on the quickstart; do both work, and how do they differ?"),
    ]
else:
    print("SARVAM_API_KEY not set -> running only probes 1-3 (no credits needed).")

rows = [run(*p) for p in probes]
OUT.parent.mkdir(exist_ok=True)
fields = ["probe", "hypothesis", "status", "error_code", "message", "first_visible_line", "latency_s"]
with OUT.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
print(f"\nSaved -> {OUT}")
