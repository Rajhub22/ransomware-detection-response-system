
"""Rule-based detection of unusually rapid file activity."""

from collections import deque
from time import monotonic


class ActivityDetector:
    """Detect rapid file activity within a configurable time window."""

    QUALIFYING_EVENTS = {"created", "modified", "deleted", "moved"}

    def __init__(
        self,
        threshold: int = 20,
        window_seconds: int = 60,
    ):
        if threshold < 1:
            raise ValueError("threshold must be at least 1.")
        if window_seconds <= 0:
            raise ValueError("window_seconds must be greater than zero.")

        self.threshold = threshold
        self.window_seconds = window_seconds
        self.events = deque()

    def record_event(self, event: dict) -> dict:
        """Record an event and return a detection assessment."""
        now = monotonic()
        cutoff = now - self.window_seconds

        # Remove events that are outside the detection time window.
        while self.events and self.events[0][0] < cutoff:
            self.events.popleft()

        event_type = event.get("event_type", "unknown")
        path = str(event.get("source_path", ""))

        # Count only file events relevant to activity detection.
        if event_type in self.QUALIFYING_EVENTS:
            self.events.append((now, path))

        count = len(self.events)
        suspicious = count >= self.threshold

        # Collect the distinct paths involved in the current window.
        involved_paths = sorted({
            recorded_path for _, recorded_path in self.events
            if recorded_path
        })

        reason = (
            "Rapid file activity threshold reached"
            if suspicious
            else "Activity below configured threshold"
        )

        return {
            "event_count": count,
            "threshold": self.threshold,
            "window_seconds": self.window_seconds,
            "suspicious": suspicious,
            "reason": reason,
            "involved_file_count": len(involved_paths),
            "involved_files": involved_paths,
        }
