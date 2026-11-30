
"""Tests for the RDRS activity detector."""

from app.detectors.rules import ActivityDetector


def test_normal_activity_does_not_trigger_alert():
    detector = ActivityDetector(threshold=5, window_seconds=60)

    result = detector.record_event({
        "event_type": "modified",
        "source_path": "data/sandbox/notes.txt",
    })

    assert result["event_count"] == 1
    assert result["suspicious"] is False


def test_rapid_activity_triggers_detection():
    detector = ActivityDetector(threshold=3, window_seconds=60)

    detector.record_event({
        "event_type": "modified",
        "source_path": "data/sandbox/a.txt",
    })
    detector.record_event({
        "event_type": "modified",
        "source_path": "data/sandbox/b.txt",
    })
    result = detector.record_event({
        "event_type": "modified",
        "source_path": "data/sandbox/c.txt",
    })

    assert result["event_count"] == 3
    assert result["suspicious"] is True
    assert result["reason"] == "Rapid file activity threshold reached"


def test_invalid_threshold_is_rejected():
    try:
        ActivityDetector(threshold=0)
    except ValueError:
        pass
    else:
        raise AssertionError("A zero threshold should be rejected.")

def test_detection_reports_involved_files():
    detector = ActivityDetector(threshold=3, window_seconds=60)

    detector.record_event({
        "event_type": "modified",
        "source_path": "data/sandbox/a.txt",
    })
    detector.record_event({
        "event_type": "modified",
        "source_path": "data/sandbox/b.txt",
    })

    result = detector.record_event({
        "event_type": "modified",
        "source_path": "data/sandbox/c.txt",
    })

    assert result["suspicious"] is True
    assert result["involved_file_count"] == 3
    assert result["involved_files"] == [
        "data/sandbox/a.txt",
        "data/sandbox/b.txt",
        "data/sandbox/c.txt",
    ]
