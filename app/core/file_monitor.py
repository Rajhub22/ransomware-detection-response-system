
"""Monitor file activity, detect threats, create incidents and respond."""

from typing import Callable

from watchdog.events import FileSystemEvent, FileSystemEventHandler
from watchdog.observers import Observer
from loguru import logger

from app.core.config import PROJECT_ROOT, load_config
from app.core.incidents import IncidentStore
from app.core.logging_config import setup_logging
from app.core.response import ResponseManager
from app.detectors.rules import ActivityDetector


class RDRSEventHandler(FileSystemEventHandler):
    """Handle file events and coordinate detection and response."""

    def __init__(
        self,
        callback: Callable[[dict], None] | None = None,
        detector: ActivityDetector | None = None,
        incident_store: IncidentStore | None = None,
        response_manager: ResponseManager | None = None,
    ):
        self.callback = callback
        self.detector = detector or ActivityDetector()
        self.incident_store = incident_store or IncidentStore()
        self.response_manager = response_manager or ResponseManager()

    def on_any_event(self, event: FileSystemEvent) -> None:
        """Process file events and respond to suspicious activity."""
        if event.is_directory:
            return

        record = {
            "event_type": event.event_type,
            "source_path": str(event.src_path),
            "is_directory": event.is_directory,
        }

        destination = getattr(event, "dest_path", None)
        if destination:
            record["destination_path"] = str(destination)

        logger.info("File activity: {}", record)

        assessment = self.detector.record_event(record)
        logger.debug("Activity assessment: {}", assessment)

        if assessment["suspicious"]:
            incident = self.incident_store.record_detection(assessment)

            logger.warning(
                "RDRS ALERT: {} events within {} seconds. "
                "Incident ID: {}.",
                assessment["event_count"],
                assessment["window_seconds"],
                incident["incident_id"],
            )

            for file_path in assessment["involved_files"]:
                try:
                    response = self.response_manager.quarantine_file(
                        file_path
                    )
                    logger.info("RDRS response action: {}", response)

                except (ValueError, FileNotFoundError, RuntimeError) as error:
                    logger.warning(
                        "Response action could not be completed for {}: {}",
                        file_path,
                        error,
                    )

        if self.callback is not None:
            self.callback(record)


def start_monitor() -> Observer:
    """Start monitoring the configured sandbox directory."""
    setup_logging()
    config = load_config()

    monitoring = config["monitoring"]
    detection = config["detection"]

    watch_path = PROJECT_ROOT / monitoring["watch_paths"][0]
    watch_path.mkdir(parents=True, exist_ok=True)

    detector = ActivityDetector(
        threshold=detection["modified_files_threshold"],
        window_seconds=detection["window_seconds"],
    )

    response_manager = ResponseManager(
        simulation_mode=config["app"].get("simulation_mode", True)
    )

    handler = RDRSEventHandler(
        detector=detector,
        response_manager=response_manager,
    )

    observer = Observer()
    observer.schedule(
        handler,
        str(watch_path),
        recursive=monitoring.get("recursive", True),
    )
    observer.start()

    logger.info("RDRS monitoring started: {}", watch_path)
    return observer
