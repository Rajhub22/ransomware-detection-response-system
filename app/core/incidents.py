
"""Create and persist structured RDRS incident records."""

import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.core.config import PROJECT_ROOT


class IncidentStore:
    """Save detected incidents as one JSON record per line."""

    def __init__(self, file_path: str | Path | None = None):
        self.file_path = (
            Path(file_path)
            if file_path is not None
            else PROJECT_ROOT / "logs" / "incidents.jsonl"
        )
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def record_detection(self, assessment: dict) -> dict:
        """Create an incident from a suspicious detection assessment."""
        if not assessment.get("suspicious", False):
            raise ValueError(
                "Cannot create an incident for non-suspicious activity."
            )

        incident = {
            "incident_id": f"RDRS-{uuid4().hex[:8].upper()}",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "severity": "high",
            "reason": assessment.get(
                "reason", "Suspicious file activity detected"
            ),
            "event_count": assessment.get("event_count", 0),
            "window_seconds": assessment.get("window_seconds", 0),
            "involved_file_count": assessment.get(
                "involved_file_count", 0
            ),
            "involved_files": assessment.get("involved_files", []),
            "status": "open",
        }

        with self.file_path.open("a", encoding="utf-8") as file:
            file.write(json.dumps(incident) + "\n")

        return incident
