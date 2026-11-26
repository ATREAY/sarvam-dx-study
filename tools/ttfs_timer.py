"""Session timer for usability tests. Measures time-to-first-success (TTFS) per stage.

Run it in a SEPARATE terminal (or on your phone via Termux) while you or a participant
work in the browser and editor. One keypress per event, so it doesn't distract.

    python tools/ttfs_timer.py P0 self          # you, the self-test
    python tools/ttfs_timer.py P1 beginner
    python tools/ttfs_timer.py P3 intermediate

Keys (each one is followed by Enter):
    n  -> current stage is done, move to the next stage
    e  -> log an error or failed attempt (you'll be asked for a short description)
    h  -> participant used outside help (Google, ChatGPT, StackOverflow, ...)
    s  -> hesitation or confusion moment (you'll be asked for a short note)
    o  -> any other observation (quote what they said while thinking aloud)
    q  -> stop early (task not completed)

At the end it asks for completion and confidence (1-5) and saves:
    data/sessions/<PID>.json        full event timeline
    data/participants.csv           one summary row per participant
"""
import csv
import json
import sys
import time
from datetime import datetime
from pathlib import Path

STAGES = [
    "1 Discover   - sarvam.ai -> find developer API docs",
    "2 Explore    - choose API + model for a chat assistant",
    "3 Account    - sign up / log in to dashboard",
    "4 API key    - create and store the key",
    "5 Setup      - Python env, pip install, env var",
    "6 First call - run official example until it succeeds",
    "7 Result     - understand the output",
    "8 Next step  - find what to build next (stop after ~5 min)",
]
FIRST_SUCCESS_STAGE = 6  # TTFS = start -> end of stage 6
ROOT = Path(__file__).resolve().parent.parent / "data"


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    pid, exp = sys.argv[1], sys.argv[2]
    events, durations = [], {}
    t_start = stage_start = time.time()
    i = 0
    print(f"Session {pid} ({exp}) started {datetime.now():%H:%M:%S}. Keys: n e h s o q\n")
    print(f"-> {STAGES[i]}")

    while i < len(STAGES):
        k = input("> ").strip().lower()
        now = time.time()
        stage = i + 1
        if k == "n":
            durations[stage] = round(now - stage_start, 1)
            print(f"   stage {stage} took {durations[stage] / 60:.1f} min")
            events.append({"t": round(now - t_start, 1), "stage": stage, "type": "stage_done"})
            i += 1
            stage_start = now
            if i < len(STAGES):
                print(f"-> {STAGES[i]}")
        elif k in ("e", "h", "s", "o"):
            kind = {"e": "error", "h": "external_help", "s": "hesitation", "o": "observation"}[k]
            note = input(f"   {kind} note: ").strip()
            events.append({"t": round(now - t_start, 1), "stage": stage, "type": kind, "note": note})
        elif k == "q":

            durations[stage] = round(now - stage_start, 1)
            break

    total = time.time() - t_start
    reached = i >= FIRST_SUCCESS_STAGE  # stage 6 was closed with 'n' = first successful call
    ttfs = sum(durations.get(s, 0) for s in range(1, FIRST_SUCCESS_STAGE + 1)) if reached else None
    conf = input("\nConfidence to keep building with the API (1-5): ").strip()
    unaided = input("Completed WITHOUT researcher help? (y/n): ").strip().lower() == "y"
    confusing = input("Most confusing step (their words): ").strip()
    smooth = input("Smoothest step (their words): ").strip()

    count = lambda t: sum(e["type"] == t for e in events)  # noqa: E731
    summary = {
        "participant": pid, "experience": exp, "date": f"{datetime.now():%Y-%m-%d}",
        "first_success": reached, "unaided": unaided,
        "ttfs_min": round(ttfs / 60, 1) if ttfs is not None else "",
        "total_min": round(total / 60, 1),
        "errors": count("error"), "external_help": count("external_help"),
        "hesitations": count("hesitation"), "confidence": conf,
        "most_confusing": confusing, "smoothest": smooth,
        **{f"stage{s}_min": round(durations.get(s, 0) / 60, 1) for s in range(1, len(STAGES) + 1)},
    }
    (ROOT / "sessions").mkdir(parents=True, exist_ok=True)
    (ROOT / "sessions" / f"{pid}.json").write_text(
        json.dumps({"summary": summary, "events": events}, indent=2, ensure_ascii=False))
    pcsv = ROOT / "participants.csv"
    rows = []
    if pcsv.exists():
        rows = [r for r in csv.DictReader(pcsv.open()) if r["participant"] != pid]
    rows.append(summary)
    with pcsv.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(summary))
        w.writeheader()
        w.writerows(rows)
    print(f"\nSaved {pid}: TTFS={summary['ttfs_min']} min, errors={summary['errors']}, "
          f"help={summary['external_help']}, confidence={conf}/5")
    print("Next: copy each error/hesitation into data/observation_log.csv with a theme + severity.")


if __name__ == "__main__":
    main()
