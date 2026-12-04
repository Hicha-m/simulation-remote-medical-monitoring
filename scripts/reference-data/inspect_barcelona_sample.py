#!/usr/bin/env python3
"""Inspect the actual track names in a locally downloaded Barcelona .vital file.

This script does not infer a patient, bed, device, absolute date or clinical profile.
It only writes the track inventory that physically exists in the source recording.

Install:
    python3 -m pip install vitaldb

Download the small candidate from the dataset referenced in data/reference-v1/barcelona/sample-candidate.json:
    curl -L 'https://physionet.org/files/barcelona-sicu-signals/1.0.0/vitals/vitals_00008.vital' \\
      -o data/reference-v1/barcelona/vitals_00008.vital

Inspect:
    python3 scripts/reference-data/inspect_barcelona_sample.py \\
      --file data/reference-v1/barcelona/vitals_00008.vital
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


CANONICAL_ALIASES = {
    "ECG_WAV": ("ECG_WAV",),
    "PLETH": ("PLETH",),
    "BP_WAV": ("BP_WAV",),
    "RESP": ("RESP",),
    "HR": ("HR",),
    "PLETH_SAT_O2": ("PLETH_SAT_O2",),
    "SBP": ("SBP",),
    "DBP": ("DBP",),
    "BP_MEAN": ("BP_MEAN",),
    "RR": ("RR",),
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", required=True, type=Path, help="Local .vital file")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data/reference-v1/barcelona/actual-track-inventory.json"),
        help="Output JSON inventory path",
    )
    args = parser.parse_args()

    if not args.file.is_file():
        print(f"File not found: {args.file}", file=sys.stderr)
        return 2

    try:
        import vitaldb
    except ImportError:
        print("Missing dependency. Install it with: python3 -m pip install vitaldb", file=sys.stderr)
        return 2

    vital = vitaldb.VitalFile(str(args.file), header_only=True)
    track_names = sorted(vital.get_track_names())
    suffixes = {name.split("/")[-1] for name in track_names}

    canonical_present = {
        canonical: any(alias in suffixes for alias in aliases)
        for canonical, aliases in CANONICAL_ALIASES.items()
    }

    duration = None
    if getattr(vital, "dtstart", None) is not None and getattr(vital, "dtend", None) is not None:
        duration = max(0.0, float(vital.dtend) - float(vital.dtstart))

    result = {
        "sourceDataset": "Barcelona SICU Signals",
        "sourceVersion": "1.0.0",
        "sourceFile": args.file.name,
        "durationSecondsFromHeader": duration,
        "trackCount": len(track_names),
        "trackNames": track_names,
        "canonicalTrackPresence": canonical_present,
        "warning": "Track presence is not a clinical interpretation. No patient, bed, device or absolute time is available in this anonymized release.",
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"\nInventory written to: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
