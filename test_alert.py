
"""Safely test RDRS alert generation using simulated file events."""

from app.core.file_monitor import RDRSEventHandler
from app.core.logging_config import setup_logging
from app.detectors.rules import ActivityDetector


class FakeEvent:
    """Represent a harmless simulated file modification."""

    event_type = "modified"
    src_path = "data/sandbox/simulated_test.txt"
    is_directory = False


def main():
    setup_logging()

    detector = ActivityDetector(
        threshold=3,
        window_seconds=60,
    )
    handler = RDRSEventHandler(detector=detector)

    print("Running safe simulated alert test...", flush=True)

    for number in range(3):
        print(f"Simulated event {number + 1}/3", flush=True)
        handler.on_any_event(FakeEvent())

    print("Test finished. Check logs/alerts.log", flush=True)


if __name__ == "__main__":
    main()
