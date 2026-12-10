#!/usr/bin/env python3
"""
Garland Submarine Detection Simulator — Training Starter
=========================================================
A NON-OPERATIONAL underwater detection TRAINING SIMULATOR.

What it does:
  Loads SIMULATED sonar contacts from sample_contacts.json, classifies
  each one as whale / ship / unknown / simulated submarine based on
  simple made-up signal patterns (frequency, speed, depth), scores
  confidence, and prints a training report.

What it does NOT do:
  - No real submarine detection, no real sonar, no surveillance.
  - No targeting, no weapons, no operational military use.
  - No real data, no real locations, no real vessels.
  - No network access. Standard library only.
  - No autonomous decisions — human review required.

Usage:
  python3 sonar_sim.py              Run the demo on sample_contacts.json
  python3 sonar_sim.py --file FILE  Use a different contacts JSON file
  python3 sonar_sim.py --help       Show help

All contacts in sample_contacts.json are made up for training.
"""

import argparse
import json
import os
import sys

DEFAULT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "sample_contacts.json")

# Simple made-up training rules. These are NOT real sonar signatures.
# They exist only so trainees can practise classifying simulated contacts.
RULES = [
    # (label, test, confidence, note)
    ("whale",
     lambda c: c["frequency_hz"] < 100 and c["speed_knots"] < 5,
     0.85, "Low frequency, slow movement — consistent with a whale call in this simulation."),
    ("ship",
     lambda c: c["frequency_hz"] >= 100 and c["depth_m"] < 20 and c["speed_knots"] >= 8,
     0.80, "Shallow, fast, mid-frequency noise — consistent with a surface ship in this simulation."),
    ("simulated submarine",
     lambda c: c["depth_m"] >= 50 and 5 <= c["speed_knots"] <= 20 and 50 <= c["frequency_hz"] <= 300,
     0.65, "Deep, steady speed, mid-frequency — matches the SIMULATED submarine pattern in this training set."),
]


def classify(contact):
    """Classify one simulated contact. Returns (label, confidence, note)."""
    for label, test, confidence, note in RULES:
        try:
            if test(contact):
                return label, confidence, note
        except (KeyError, TypeError):
            continue
    return ("unknown", 0.40,
            "Does not match any training pattern — mark as unknown and review by hand.")


def load_contacts(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        return data.get("contacts", [])
    return data


def main():
    parser = argparse.ArgumentParser(
        description="Garland Submarine Detection Simulator — training only. "
                    "All data is simulated; not for real detection.")
    parser.add_argument("--file", default=DEFAULT_FILE,
                        help="Path to a contacts JSON file (default: sample_contacts.json)")
    args = parser.parse_args()

    print("=" * 64)
    print("GARLAND SUBMARINE DETECTION SIMULATOR — TRAINING ONLY")
    print("All contacts are SIMULATED. Not for real detection.")
    print("=" * 64)
    print()

    try:
        contacts = load_contacts(args.file)
    except FileNotFoundError:
        print("ERROR: contacts file not found: %s" % args.file)
        return 1
    except (json.JSONDecodeError, ValueError) as exc:
        print("ERROR: could not read contacts file: %s" % exc)
        return 1

    if not contacts:
        print("No contacts in file.")
        return 0

    counts = {}
    for contact in contacts:
        label, confidence, note = classify(contact)
        counts[label] = counts.get(label, 0) + 1
        print("Contact %s — %s" % (contact.get("id", "?"),
                                    contact.get("name", "Unnamed contact")))
        print("  Signal: %s Hz, %s knots, %s m deep, bearing %s" % (
            contact.get("frequency_hz", "?"),
            contact.get("speed_knots", "?"),
            contact.get("depth_m", "?"),
            contact.get("bearing_deg", "?")))
        print("  Classification: %s (confidence %.0f%%)" % (label, confidence * 100))
        print("  Note: %s" % note)
        if label == "simulated submarine":
            print("  TRAINING ACTION: flag for instructor review — this is a SIMULATED")
            print("  contact only. Do NOT treat it as a real detection.")
        print()

    print("-" * 64)
    print("TRAINING REPORT — %d simulated contacts" % len(contacts))
    for label in ("whale", "ship", "simulated submarine", "unknown"):
        if counts.get(label):
            print("  %-22s %d" % (label, counts[label]))
    print()
    print("Reminder: this is a training simulator with made-up data.")
    print("It cannot detect real submarines. Human review required.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
