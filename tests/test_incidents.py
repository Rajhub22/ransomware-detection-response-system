
"""Automated tests for RDRS incident recording."""

import json

import pytest

from app.core.incidents import IncidentStore


def test_suspicious_detection_creates_incident(tmp_path):
    """A suspicious assessment should create a saved incident."""
    incident_file = tmp_path / "incidents.jsonl"
    store = IncidentStore(file_path=incident_file)

    assessment = {
        "suspicious": True,
        "reason": "Rapid file activity threshold reached",
        "event_count": 25,
        "window_seconds": 60,
        "involved_file_count": 2,
        "involved_files": [
            "data/sandbox/file1.txt",
            "data/sandbox/file2.txt",
        ],
    }

    incident = store.record_detection(assessment)

    assert incident_file.exists()
    assert incident["incident_id"].startswith("RDRS-")
    assert incident["severity"] == "high"
    assert incident["status"] == "open"
    assert incident["event_count"] == 25
    assert incident["involved_file_count"] == 2

    saved_record = json.loads(
        incident_file.read_text(encoding="utf-8").strip()
    )

    assert saved_record == incident


def test_normal_activity_does_not_create_incident(tmp_path):
    """A non-suspicious assessment must not create an incident."""
    incident_file = tmp_path / "incidents.jsonl"
    store = IncidentStore(file_path=incident_file)

    assessment = {
        "suspicious": False,
        "reason": "Activity below configured threshold",
        "event_count": 2,
        "window_seconds": 60,
        "involved_file_count": 1,
        "involved_files": ["data/sandbox/normal.txt"],
    }

    with pytest.raises(ValueError):
        store.record_detection(assessment)

    assert not incident_file.exists()


def test_incident_store_appends_multiple_records(tmp_path):
    """Multiple incidents should be saved as separate JSON lines."""
    incident_file = tmp_path / "incidents.jsonl"
    store = IncidentStore(file_path=incident_file)

    assessment = {
        "suspicious": True,
        "reason": "Rapid file activity threshold reached",
        "event_count": 25,
        "window_seconds": 60,
        "involved_file_count": 1,
        "involved_files": ["data/sandbox/test.txt"],
    }

    first_incident = store.record_detection(assessment)
    second_incident = store.record_detection(assessment)

    records = [
        json.loads(line)
        for line in incident_file.read_text(encoding="utf-8").splitlines()
    ]

    assert len(records) == 2
    assert records[0]["incident_id"] == first_incident["incident_id"]
    assert records[1]["incident_id"] == second_incident["incident_id"]
    assert first_incident["incident_id"] != second_incident["incident_id"]
