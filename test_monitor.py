
"""Run the RDRS file monitor for a short manual test."""

import time

from app.core.file_monitor import start_monitor

observer = start_monitor()

print("RDRS monitor is running.")
print("Create or edit a file inside data/sandbox.")
print("Press Ctrl+C to stop monitoring.")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\nStopping RDRS monitor...")
    observer.stop()
    observer.join()
    print("RDRS monitor stopped.")
