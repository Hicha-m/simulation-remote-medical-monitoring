#!/usr/bin/env python3
"""Inspect the actual track names and header duration in a Barcelona .vital file.

This deliberately does not map track names to project parameter codes.
A mapping must only be added after the exact source inventory, units and
sampling rates have been reviewed.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys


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
        print(
            "Missing dependency. Install it with: python3 -m pip install vitaldb",
            file=sys.stderr,
        )
        return 2

    try:
        vital = vitaldb.VitalFile(str(args.file), header_only=True)
        track_names = sorted(vital.get_track_names())
    except Exception as exc:  # noqa: BLE001 - report format/library errors to the user
        print(f"Could not inspect .vital header: {exc}", file=sys.stderr)
        return 1

    duration = None
    start = getattr(vital, "dtstart", None)
    end = getattr(vital, "dtend", None)
    if start is not None and end is not None:
        duration = max(0.0, float(end) - float(start))

    result = {
        "sourceDataset": "Barcelona SICU Signals",
        "sourceVersion": "1.0.0",
        "sourceFile": args.file.name,
        "durationSecondsFromHeader": duration,
        "trackCount": len(track_names),
        "trackNames": track_names,
        "trackNamesVerified": True,
        "mappingStatus": "not_mapped",
        "warning": (
            "Track names are taken from the binary header. They have not been "
            "mapped to project parameter codes. No patient, bed, device or "
            "absolute time is available in this anonymized release."
        ),
    }

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(result, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"\nInventory written to: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
