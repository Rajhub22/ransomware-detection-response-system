
"""Tests for the RDRS filesystem event handler."""

from app.core.file_monitor import RDRSEventHandler


class FakeEvent:
    """A simple filesystem event for testing."""

    event_type = "created"
    src_path = "data/sandbox/test_sample.txt"
    is_directory = False


def test_handler_records_file_event():
    captured_events = []
    handler = RDRSEventHandler(callback=captured_events.append)

    handler.on_any_event(FakeEvent())

    assert len(captured_events) == 1
    assert captured_events[0]["event_type"] == "created"
    assert captured_events[0]["source_path"] == (
        "data/sandbox/test_sample.txt"
    )


def test_handler_ignores_directory_events():
    captured_events = []
    handler = RDRSEventHandler(callback=captured_events.append)

    event = FakeEvent()
    event.is_directory = True

    handler.on_any_event(event)

    assert captured_events == []
