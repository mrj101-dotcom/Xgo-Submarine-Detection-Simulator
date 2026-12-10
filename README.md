# Garland Submarine Detection Simulator — Training Starter

**Price: US$99 one-off — By Joel Garland — Garland AI**

A simple, non-operational underwater detection **training simulator**.
It teaches the idea of classifying sonar contacts from made-up signal
patterns — it does not detect anything real.

## What it is

- `sonar_sim.py` — a small Python tool (standard library only, no network).
  It loads simulated sonar contacts, classifies each one, scores
  confidence, and prints a training report.
- `sample_contacts.json` — 10 made-up sonar contacts for training.
- `config.example.json` — example settings. No real keys.
- `SAFETY.md` — what this tool must never be used for.

## What it does

- Loads simulated contacts with frequency, speed, depth and bearing.
- Classifies each contact as **whale / ship / unknown / simulated submarine**
  using simple made-up training patterns:
  - Whale — low frequency, slow movement.
  - Ship — shallow, fast, mid-frequency noise.
  - Simulated submarine — deep, steady speed, mid-frequency.
  - Unknown — matches no training pattern.
- Scores a confidence for each classification.
- Prints a training report with counts per classification.
- Flags simulated-submarine contacts for instructor review.

## Setup in 5 steps

1. Unzip the pack into a folder.
2. Check you have Python 3 (run `python3 --version`).
3. Open a terminal in that folder.
4. Run the demo: `python3 sonar_sim.py`
5. Try your own simulated data: edit a copy of `sample_contacts.json`
   and run `python3 sonar_sim.py --file your-file.json`

## Buyer needs

- A computer with Python 3. Nothing else. No API key, no account,
  no internet connection, no real sonar equipment.

## What it does NOT do — honest limits

- **Not for real submarine detection.** All data is simulated and made up.
- **Not for operational military use.** Training simulator only.
- **Not a replacement for real sonar.** Real sonar is specialised
  hardware and software operated by trained people.
- **No real data.** No real submarines, no real vessels, no real
  locations, no real sonar recordings.
- **No surveillance, no targeting, no weapons.** See `SAFETY.md`.
- **No autonomous decisions.** A human must review every result.
  A classification here is a training guess, not a detection.
- No guarantee of accuracy, sales, income, or results.

## WorkCover note

Joel is on WorkCover (Queensland claim S26VD425208) and has told AWX
he can't work at the moment. This is a ready-made template, not a
service — no custom work, no client calls, no delivery work included.
Joel must check with Aidan Penfound / WorkCover before taking any
paid freelance work.
