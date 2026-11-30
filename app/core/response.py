
"""Provide safe, simulation-only ransomware response actions."""

from pathlib import Path

from app.core.config import PROJECT_ROOT


class ResponseManager:
    """Simulate quarantine actions without modifying real files."""

    def __init__(
        self,
        sandbox_dir: str | Path | None = None,
        quarantine_dir: str | Path | None = None,
        simulation_mode: bool = True,
    ):
        self.sandbox_dir = Path(
            sandbox_dir or PROJECT_ROOT / "data" / "sandbox"
        ).resolve()

        self.quarantine_dir = Path(
            quarantine_dir or PROJECT_ROOT / "data" / "quarantine"
        ).resolve()

        self.simulation_mode = simulation_mode

        self.quarantine_dir.mkdir(parents=True, exist_ok=True)

    def quarantine_file(self, file_path: str | Path) -> dict:
        """Prepare a quarantine action for a file in the sandbox."""
        source = Path(file_path).resolve()

        if not source.is_relative_to(self.sandbox_dir):
            raise ValueError("Only files inside the sandbox are allowed.")

        if not source.exists() or not source.is_file():
            raise FileNotFoundError(f"Sandbox file not found: {source}")

        destination = self.quarantine_dir / source.name

        if not self.simulation_mode:
            raise RuntimeError(
                "Actual file movement is disabled in this project version."
            )

        return {
            "action": "quarantine",
            "status": "simulated",
            "simulation_mode": True,
            "source_path": str(source),
            "planned_quarantine_path": str(destination),
            "file_moved": False,
            "message": (
                "Quarantine action simulated successfully. "
                "The original file was not moved or modified."
            ),
        }
