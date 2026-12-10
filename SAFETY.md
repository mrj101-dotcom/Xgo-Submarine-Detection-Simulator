# Safety — Garland Submarine Detection Simulator

This is a **non-operational training simulator**. It is not a detection
system, and it must never be used as one.

## Never use this for

- Real submarine detection or real sonar work.
- Operational military use of any kind.
- Surveillance of real vessels, people, or locations.
- Targeting, weapons, or combat operations.
- Decisions about real vessels or real safety at sea.

## What it actually is

- A Python script that reads **made-up** contacts from a JSON file.
- Classification rules that were invented for training — they are
  not real sonar signatures and do not correspond to any real vessel.
- A printed training report. Nothing more.

## Human-in-the-loop only

- Every classification is a training guess with a confidence score.
- A human must review every result. The tool makes no decisions,
  takes no action, and contacts no system.
- If a contact is classified "simulated submarine", that means it
  matched a made-up pattern in a demo file. It is not a detection.

## Data

- All contacts in `sample_contacts.json` are fictional.
- No real locations, no real vessels, no real sonar data.
- Do not feed real or classified data into this tool.
