# Xgo Submarine Detection Simulator — Training Starter

**Price: US$99 one-off — By Joel Garland — Xgo AI**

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

## Try it — example output

```bash
python3 sonar_sim.py
python3 sonar_sim.py --help
```

```
Contact SIM-003 — Sample Contact Charlie
  Signal: 120 Hz, 10 knots, 120 m deep, bearing 270
  Classification: simulated submarine (confidence 65%)
  TRAINING ACTION: flag for instructor review — this is a SIMULATED
  contact only. Do NOT treat it as a real detection.

TRAINING REPORT — 10 simulated contacts
  whale                  3
  ship                   3
  simulated submarine    3
  unknown                1
```

A missing file, bad JSON, or a file that is not a list of contacts
gives a clear `ERROR:` message and exit code 1 — not a crash.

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

## Speed — quicker response time

- **Demo mode is instant.** This tool runs offline on your own computer — no network, no account, no API key, and no artificial delays. A demo scan runs in well under a second.
- **Live speed, where it applies, depends on the buyer's computer, model, and endpoint** — not on Xgo. Small local models are faster; large models are slower.
- Speed here means the demo is instant and there is nothing to wait for — not a claim to be faster than ChatGPT, Grok, or any big platform.

## How Xgo compares with the big platforms — honestly

- **Simple:** single-file or standard-library code a buyer can read, edit, and run on their own computer. No hidden service, no black box, no 100-file install.
- **Offline demo, no subscription:** the demo runs with no account, no API key, and no internet connection. One-off price, no monthly fee, no per-message bill.
- **Yours to keep:** the files are the buyer's to run and change. No account to be locked out of, no platform change that takes a feature away overnight.
- **Honest limits, in writing:** every pack says what it does not do.

We do **not** claim to outperform Grok / xAI, OpenAI, or any big platform on capability, speed, or scale. They are far bigger systems, built by far bigger teams. Xgo wins on being small, simple, readable, cheap, and yours.

## Google Gemini (1.3.2)

**What Gemini can do:** Google's Gemini models (for example `gemini-3.8-flash`) understand text and images, handle long documents, and answer fast through the Gemini API. You use your own API key from Google AI Studio — see `GEMINI.md` for the exact endpoint, model, and setup.

**Gemini 3 models (Dec 2026):** default `gemini-3.8-flash` — 1,048,576-token context, up to 64,000 tokens of output, multimodal text/image/audio/video input, $0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026. Pro option `gemini-3-pro` — $1.25/$5.00 per 1M tokens, 2M context for paid customers. Gemini 3 Flash Preview — $0.50/$3.00, 1M context.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.

**What this product does with it:** Optional upgrade: ask Gemini to explain a classification result in plain language for a training debrief. Only ever use the simulated contacts — this simulator detects nothing real. The simulator itself stays local and offline.

**Honest limits:** This product does not beat Gemini on raw capability, model size, or scale — Gemini is Google's model, and this starter simply gives you a simple way to use it. Gemini needs internet, your own key, and Google's usage terms (which may include charges). The product still works fully offline without Gemini. Gemini can get things wrong, so check its answers before acting on them. What Xgo offers instead is honest and simple: a one-off price, no subscription, no account needed, and a starter made to help people.

## Future-proofing (v1.3.2 — Dec 2026)

- **Version:** 1.3.2.
- **New in 1.3.2:** Gemini 3 models — default `gemini-3.8-flash`, pro option `gemini-3-pro` — see `GEMINI.md`; version bump only, no price change. Python tools print it with `--version`; HTML products carry it in this README and in a comment at the top of the file.
- **New in v1.3.0:** `config.example.json` is now actually read — copy it to `config.json` next to the tool to change the flag threshold and warning levels; a bad config warns and falls back to defaults instead of crashing.
- **How to run it:** python3 sonar_sim.py --demo. Run the demo first after any change — if the demo works, the product works.
- **How to update it:** Edit the files in this folder, re-run the demo / checks above, then re-zip the folder. Keep the price and the honest limits in this README the same unless you deliberately change them.
- **If a platform changes its API:** There is no external API here: it classifies simulated contacts from a local JSON file. Nothing a platform changes can break it — just re-run it after a Python upgrade.
- **No API keys included:** No key, token, password or account is included in this product. Any live connection needs the buyer's own key/token, kept in an environment variable or in their own config file — never in the code, and never shared.
- **What stays working:** The offline demo needs nothing from the internet and no account, so it keeps working even if a platform, a model provider or a browser changes. That is the part to re-test first.
