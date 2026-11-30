
"""Automated tests for the RDRS response manager."""

from pathlib import Path

import pytest

from app.core.response import ResponseManager


def test_quarantine_action_is_simulated(tmp_path):
    """A valid sandbox file should receive a simulated action."""
    sandbox = tmp_path / "sandbox"
    quarantine = tmp_path / "quarantine"
    sandbox.mkdir()

    sample_file = sandbox / "test_file.txt"
    sample_file.write_text("Safe test content", encoding="utf-8")

    manager = ResponseManager(
        sandbox_dir=sandbox,
        quarantine_dir=quarantine,
        simulation_mode=True,
    )

    result = manager.quarantine_file(sample_file)

    assert result["action"] == "quarantine"
    assert result["status"] == "simulated"
    assert result["simulation_mode"] is True
    assert result["file_moved"] is False
    assert sample_file.exists()
    assert result["planned_quarantine_path"] == str(
        quarantine.resolve() / "test_file.txt"
    )


def test_file_outside_sandbox_is_rejected(tmp_path):
    """Files outside the sandbox must not be accepted."""
    sandbox = tmp_path / "sandbox"
    quarantine = tmp_path / "quarantine"
    sandbox.mkdir()

    outside_file = tmp_path / "outside.txt"
    outside_file.write_text("Outside file", encoding="utf-8")

    manager = ResponseManager(
        sandbox_dir=sandbox,
        quarantine_dir=quarantine,
    )

    with pytest.raises(ValueError):
        manager.quarantine_file(outside_file)


def test_missing_file_is_rejected(tmp_path):
    """A missing sandbox file must raise an error."""
    sandbox = tmp_path / "sandbox"
    quarantine = tmp_path / "quarantine"
    sandbox.mkdir()

    manager = ResponseManager(
        sandbox_dir=sandbox,
        quarantine_dir=quarantine,
    )

    with pytest.raises(FileNotFoundError):
        manager.quarantine_file(sandbox / "missing.txt")


def test_actual_file_movement_is_disabled(tmp_path):
    """Actual quarantine must remain disabled."""
    sandbox = tmp_path / "sandbox"
    quarantine = tmp_path / "quarantine"
    sandbox.mkdir()

    sample_file = sandbox / "safe.txt"
    sample_file.write_text("Do not move", encoding="utf-8")

    manager = ResponseManager(
        sandbox_dir=sandbox,
        quarantine_dir=quarantine,
        simulation_mode=False,
    )

    with pytest.raises(RuntimeError):
        manager.quarantine_file(sample_file)

    assert sample_file.exists()
