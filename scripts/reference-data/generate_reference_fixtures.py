#!/usr/bin/env python3
"""Regenerate the deterministic, explicitly non-clinical reference fixtures.

Run from any directory:
    python3 scripts/reference-data/generate_reference_fixtures.py
Check committed fixtures without changing them:
    python3 scripts/reference-data/generate_reference_fixtures.py --check

Only Python's standard library is required.
"""
from __future__ import annotations

import argparse
import csv
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "reference-v1" / "synthetic"

HEADER = [
    "scenario_id", "sequence", "offset_seconds", "patient_id", "unit_id",
    "virtual_slot_id", "bed_id", "device_id", "parameter_code", "value",
    "unit", "quality_status", "provenance",
]
PARAMETERS = [
    ("heart-rate", "bpm"),
    ("spo2", "%"),
    ("blood-pressure-systolic", "mm[Hg]"),
    ("blood-pressure-diastolic", "mm[Hg]"),
    ("respiratory-rate", "/min"),
]
REA_BEDS = [f"REA-BED-{i:02d}" for i in range(1, 7)]


def measurement_values(device_index: int, second: int) -> list[int]:
    """Deterministic transport-test values; not clinical reference values."""
    i = device_index
    t = second
    return [
        68 + ((i * 3 + t) % 17),
        95 + ((i + t) % 4),
        112 + ((i * 2 + t) % 12),
        70 + ((i + t) % 8),
        13 + ((i * 2 + t) % 5),
    ]


def measurements_csv(device_count: int, scenario_id: str, physical_mapping: bool) -> str:
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(HEADER)

    for second in range(60):
        for i in range(1, device_count + 1):
            suffix = f"{i:03d}"
            patient_prefix = "SYN-REA-PAT-" if physical_mapping else "LOAD-PAT-"
            device_prefix = "SYN-REA-MON-" if physical_mapping else "LOAD-MON-"
            patient_id = patient_prefix + suffix
            device_id = device_prefix + suffix
            bed_id = REA_BEDS[i - 1] if physical_mapping else ""
            virtual_slot = "" if physical_mapping else f"LOAD-SLOT-{suffix}"

            for parameter_index, ((code, unit), value) in enumerate(
                zip(PARAMETERS, measurement_values(i, second))
            ):
                sequence = (i - 1) * 100000 + second * len(PARAMETERS) + parameter_index + 1
                writer.writerow([
                    scenario_id, sequence, second, patient_id, "UNIT-REA-ADU",
                    virtual_slot, bed_id, device_id, code, value, unit, "UNKNOWN",
                    "synthetic_load_fixture",
                ])
    return out.getvalue()


def events_csv() -> str:
    out = io.StringIO(newline="")
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow([
        "scenario_id", "event_id", "offset_seconds", "scope", "scope_id",
        "event_type", "provenance", "clinical_interpretation",
    ])
    writer.writerows([
        ["TECH-01", "TECH-001", 0, "device", "SYN-REA-MON-003", "connected", "synthetic_scenario", "none"],
        ["TECH-01", "TECH-002", 10, "device", "SYN-REA-MON-003", "device_connection_lost", "synthetic_scenario", "none"],
        ["TECH-01", "TECH-003", 20, "device", "SYN-REA-MON-003", "device_connection_restored", "synthetic_scenario", "none"],
        ["TECH-01", "TECH-004", 25, "central", "CENTRAL-REA-01", "central_link_lost", "synthetic_scenario", "none"],
        ["TECH-01", "TECH-005", 35, "central", "CENTRAL-REA-01", "central_link_restored", "synthetic_scenario", "none"],
    ])
    return out.getvalue()


def expected_files() -> dict[Path, str]:
    return {
        DATA / "rea_6beds_measurements.csv": measurements_csv(6, "REF-REA-6", True),
        DATA / "load_16_monitor_measurements.csv": measurements_csv(16, "LOAD-16", False),
        DATA / "device_events.csv": events_csv(),
    }


def validate_text(relative_path: str, content: str) -> None:
    rows = list(csv.DictReader(io.StringIO(content)))
    if relative_path.endswith("rea_6beds_measurements.csv"):
        assert len(rows) == 6 * 60 * 5, len(rows)
        assert {r["bed_id"] for r in rows} == set(REA_BEDS)
        assert len({r["patient_id"] for r in rows}) == 6
        assert all(r["provenance"] == "synthetic_load_fixture" for r in rows)
    elif relative_path.endswith("load_16_monitor_measurements.csv"):
        assert len(rows) == 16 * 60 * 5, len(rows)
        assert len({r["patient_id"] for r in rows}) == 16
        assert len({r["virtual_slot_id"] for r in rows}) == 16
        assert all(r["bed_id"] == "" for r in rows), "Load-test patients must not be assigned to fictional map beds."
    elif relative_path.endswith("device_events.csv"):
        assert len(rows) == 5
        assert all(r["clinical_interpretation"] == "none" for r in rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare generated fixtures with committed files.")
    args = parser.parse_args()

    failed = False
    for path, expected in expected_files().items():
        relative = path.relative_to(ROOT).as_posix()
        validate_text(relative, expected)
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                print(f"MISMATCH: {relative}")
                failed = True
            else:
                print(f"OK: {relative}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8", newline="")
            print(f"WROTE: {relative} ({len(expected.splitlines()) - 1} rows)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
