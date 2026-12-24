#!/usr/bin/env python3
"""Validate the reference dataset bundle without external dependencies."""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "reference-v1"
FACILITY_MAP = ROOT / "docs" / "analyse" / "monitorage-hospitalier" / "11-maquette-etablissement" / "facility-map-v1.json"


class ValidationError(Exception):
    """Raised when a fixture violates the reference dataset contract."""


def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        raise ValidationError(f"Missing file: {path.relative_to(ROOT)}")
    with path.open(encoding="utf-8-sig", newline="") as stream:
        lines = list(csv.reader(stream))
    require(bool(lines), f"Empty file: {path.relative_to(ROOT)}")
    header, body = lines[0], lines[1:]
    for number, line in enumerate(body, start=2):
        require(len(line) == len(header),
                f"{path.relative_to(ROOT)}: record {number} has {len(line)} columns, header has {len(header)}")
    return [dict(zip(header, line)) for line in body]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationError(message)


def validate_six_bed_fixture() -> list[str]:
    path = DATA / "synthetic" / "rea_6beds_measurements.csv"
    rows = read_csv(path)
    expected_beds = {f"REA-BED-{i:02d}" for i in range(1, 7)}
    expected_parameters = {
        "heart-rate", "spo2", "blood-pressure-systolic", "blood-pressure-diastolic", "respiratory-rate"
    }

    require(len(rows) == 1800, f"REF-REA-6: expected 1800 rows, got {len(rows)}")
    require({r["bed_id"] for r in rows} == expected_beds, "REF-REA-6: unexpected bed set")
    require(len({r["patient_id"] for r in rows}) == 6, "REF-REA-6: expected 6 patients")
    require(len({r["device_id"] for r in rows}) == 6, "REF-REA-6: expected 6 devices")
    require({r["scenario_id"] for r in rows} == {"REF-REA-6"}, "REF-REA-6: scenario id mismatch")
    require({r["provenance"] for r in rows} == {"synthetic_load_fixture"}, "REF-REA-6: provenance mismatch")
    require({r["quality_status"] for r in rows} == {"UNKNOWN"}, "REF-REA-6: quality must remain UNKNOWN")
    require({r["parameter_code"] for r in rows} == expected_parameters, "REF-REA-6: parameter set mismatch")

    # One value for every parameter, every second, for each device.
    counts = Counter((r["device_id"], r["offset_seconds"], r["parameter_code"]) for r in rows)
    require(all(v == 1 for v in counts.values()), "REF-REA-6: duplicate device/time/parameter row")
    require(len(counts) == 6 * 60 * 5, "REF-REA-6: missing device/time/parameter combination")

    facility = json.loads(FACILITY_MAP.read_text(encoding="utf-8"))
    rea = next((u for u in facility["careUnits"] if u["id"] == "UNIT-REA-ADU"), None)
    require(rea is not None, "Facility map has no UNIT-REA-ADU")
    require(set(rea["bedPositionIds"]) == expected_beds, "Fixture beds do not match the facility map")

    return ["REF-REA-6: 1,800 observations; 6 patients/devices; exact match to 6 ICU bed positions."]


def validate_load_fixture() -> list[str]:
    path = DATA / "synthetic" / "load_16_monitor_measurements.csv"
    rows = read_csv(path)
    expected_parameters = {
        "heart-rate", "spo2", "blood-pressure-systolic", "blood-pressure-diastolic", "respiratory-rate"
    }

    require(len(rows) == 4800, f"LOAD-16: expected 4800 rows, got {len(rows)}")
    require({r["scenario_id"] for r in rows} == {"LOAD-16"}, "LOAD-16: scenario id mismatch")
    require(len({r["patient_id"] for r in rows}) == 16, "LOAD-16: expected 16 virtual patients")
    require(len({r["device_id"] for r in rows}) == 16, "LOAD-16: expected 16 virtual devices")
    require(len({r["virtual_slot_id"] for r in rows}) == 16, "LOAD-16: expected 16 virtual slots")
    require(all(not r["bed_id"] for r in rows), "LOAD-16: virtual patient unexpectedly has a physical bed")
    require({r["parameter_code"] for r in rows} == expected_parameters, "LOAD-16: parameter set mismatch")
    require({r["provenance"] for r in rows} == {"synthetic_load_fixture"}, "LOAD-16: provenance mismatch")
    require({r["quality_status"] for r in rows} == {"UNKNOWN"}, "LOAD-16: quality must remain UNKNOWN")

    return ["LOAD-16: 4,800 observations; 16 virtual patients/devices/slots; zero physical beds."]


def validate_technical_events() -> list[str]:
    rows = read_csv(DATA / "synthetic" / "device_events.csv")
    expected = [
        "connected",
        "device_connection_lost",
        "device_connection_restored",
        "central_link_lost",
        "central_link_restored",
    ]
    require([r["event_type"] for r in rows] == expected, "TECH-01: event sequence mismatch")
    require(len({r["event_id"] for r in rows}) == 5, "TECH-01: event ids must be unique")
    known_devices = {r["device_id"] for r in read_csv(DATA / "synthetic" / "rea_6beds_measurements.csv")}
    require({r["scope_id"] for r in rows if r["scope"] == "device"} <= known_devices,
            "TECH-01: event refers to a device absent from REF-REA-6")
    require({r["provenance"] for r in rows} == {"synthetic_scenario"}, "TECH-01: provenance mismatch")
    require({r["clinical_interpretation"] for r in rows} == {"none"}, "TECH-01: events must remain technical only")
    return ["TECH-01: 5 ordered, synthetic technical events; no clinical interpretation."]


def validate_mimic_movements() -> list[str]:
    path = DATA / "mimic" / "map01_movements.csv"
    rows = read_csv(path)
    expected_transfer_ids = ["36381328", "30876334", "30037221", "34768989"]
    require(len(rows) == 4, f"MAP-01: expected 4 source movements, got {len(rows)}")
    require([r["transfer_id"] for r in rows] == expected_transfer_ids, "MAP-01: source transfer IDs/order mismatch")
    require({r["source_dataset"] for r in rows} == {"MIMIC-IV Demo"}, "MAP-01: source dataset mismatch")
    require({r["source_version"] for r in rows} == {"2.2"}, "MAP-01: source version mismatch")
    require({r["subject_id"] for r in rows} == {"10019568"}, "MAP-01: subject mismatch")
    require({r["hadm_id"] for r in rows} == {"28710730"}, "MAP-01: encounter mismatch")
    for previous, current in zip(rows, rows[1:]):
        if previous["outtime"] and current["intime"]:
            require(previous["outtime"] == current["intime"], "MAP-01: movement interval boundary mismatch")
    require(rows[1]["careunit"] == "Trauma SICU (TSICU)", "MAP-01: source unit lost")
    require(rows[1]["mapping_status"] == "functional-adaptation", "MAP-01: TSICU mapping caveat lost")
    discharge = rows[-1]
    require(discharge["eventtype"] == "discharge", "MAP-01: final movement is not discharge")
    require(discharge["mapping_status"] == "no_bed_on_discharge", "MAP-01: discharge mapping status mismatch")
    require(not discharge["target_unit_id"] and not discharge["target_room_id"] and not discharge["target_bed_id"],
            "MAP-01: discharge must not create a target bed")
    return ["MAP-01: 4 MIMIC transfer IDs retained; synthetic target mapping separate; discharge has no target bed."]


def validate_metadata() -> list[str]:
    manifest = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
    scenarios = json.loads((DATA / "synthetic" / "scenarios.json").read_text(encoding="utf-8"))
    candidate = json.loads((DATA / "barcelona" / "sample-candidate.json").read_text(encoding="utf-8"))
    require(manifest["nonClinical"] is True, "Manifest must declare the dataset non-clinical")
    require(len(manifest["sources"]) >= 2, "Manifest must list MIMIC and Barcelona sources")
    require(not candidate["trackNamesVerified"], "Do not mark Barcelona tracks verified before inspecting the binary")
    require(candidate["file"] == "vitals/vitals_00008.vital", "Unexpected Barcelona source candidate")
    require(candidate["catalogueMetadata"]["tracks"] == 26, "Barcelona candidate metadata changed; recheck source catalogue")
    require(len(scenarios["scenarios"]) == 4, "Expected 4 declared scenarios")
    return ["Metadata: manifest, source licences, scenario count and unverified Barcelona track status checked."]


def main() -> int:
    checks = [
        validate_six_bed_fixture,
        validate_load_fixture,
        validate_technical_events,
        validate_mimic_movements,
        validate_metadata,
    ]
    try:
        results = []
        for check in checks:
            results.extend(check())
    except (ValidationError, KeyError, ValueError, OSError, StopIteration) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1

    for result in results:
        print(f"PASS: {result}")
    print(f"\nAll {len(results)} reference dataset checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
