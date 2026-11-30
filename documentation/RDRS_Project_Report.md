# RANSOMWARE DETECTION & RESPONSE SYSTEM
## Project Report

**Internship Domain:** Cybersecurity  
**Project Title:** Ransomware Detection & Response System (RDRS)  
**Project Code:** PROJ-RANS-260629  
**Technology:** Python  
**Python Version:** 3.12.10  
**Project Environment:** Development / Simulation Mode  

---

# 1. Abstract

The Ransomware Detection and Response System (RDRS) is a Python-based cybersecurity project developed to monitor file-system activity, identify potentially suspicious behaviour, generate security alerts, maintain incident records, and simulate response actions.

Ransomware is a type of malicious software that can encrypt or otherwise make files inaccessible. Unusually rapid file modifications and renaming activities can be indicators of suspicious behaviour.

RDRS uses file-system monitoring and configurable detection rules to identify rapid file activity within a defined time window. When the configured threshold is reached, the system creates an incident record and performs a simulated quarantine response.

A Streamlit-based dashboard provides a visual interface for reviewing logged activity, alerts, incidents, and response actions.

The project operates in simulation mode and uses a controlled sandbox environment for testing.

# 2. Introduction

Cybersecurity systems help protect digital information against malicious activities and unauthorised access.

Ransomware is a significant security threat because it can prevent users from accessing important files. Detecting suspicious file activity early can help security teams investigate potential incidents.

The Ransomware Detection & Response System demonstrates a basic automated approach to monitoring file activity, identifying suspicious patterns, maintaining incident records, and preparing response actions.

The project is developed using Python and modular programming principles.

# 3. Problem Statement

Ransomware may modify or encrypt multiple files within a short period of time. Without appropriate monitoring, unusual file activity may go unnoticed.

The project addresses this problem by developing a system that:

- Monitors file-system events in a designated directory.
- Identifies unusually rapid file activity.
- Generates alerts when configured thresholds are reached.
- Maintains structured incident records.
- Simulates quarantine actions.
- Provides a dashboard for reviewing security activity.

# 4. Project Objectives

The main objectives are:

1. Implement file-system activity monitoring.
2. Detect rapid file modifications and other qualifying file events.
3. Calculate file entropy to understand file-data randomness.
4. Generate security alerts for suspicious activity.
5. Store detected incidents in a structured format.
6. Implement safe, simulation-only response actions.
7. Develop a dashboard to display monitoring and incident information.
8. Validate functionality using automated tests.

# 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12.10 | Main programming language |
| Watchdog | File-system event monitoring |
| Streamlit | Web-based dashboard |
| Pandas | Dashboard data handling |
| PyYAML | Configuration file management |
| Loguru | Application logging |
| Pytest | Automated testing |
| Visual Studio Code | Development environment |

# 6. System Architecture

The RDRS application consists of interconnected modules.

### 6.1 File Monitoring Module

The monitoring module uses the Watchdog library to observe file-system events inside the configured sandbox directory.

It records events such as:
- File creation
- File modification
- File deletion
- File movement

### 6.2 Detection Module

The detection module analyses qualifying file events.

It uses a configurable event threshold and time window to identify unusually rapid file activity.

The current configuration uses:
- Detection window: 60 seconds
- Modified-file activity threshold: 20 events

When the threshold is reached, the activity is classified as suspicious.

### 6.3 Entropy Calculation Module

The entropy module calculates Shannon entropy from file data.

Entropy is measured in bits per byte, with values ranging from 0 to 8.

Higher entropy can indicate more random-looking data, which may occur in encrypted files. However, high entropy alone does not prove ransomware activity.

### 6.4 Incident Management Module

When suspicious activity is detected, the incident management module creates a structured incident record.

Each record contains:
- Incident ID
- Timestamp
- Severity
- Detection reason
- Event count
- Involved file information
- Incident status

Incident records are stored in JSON Lines format.

### 6.5 Response Module

The response module demonstrates a simulated quarantine operation.

It validates that the selected file belongs to the designated sandbox and prepares a quarantine destination.

In the current implementation, the original file is not moved or modified.

### 6.6 Logging Module

The logging module maintains separate application logs for system activity, events, alerts, errors, and audit information.

These logs help review system behaviour and investigate detected activity.

### 6.7 Dashboard Module

The Streamlit dashboard provides a visual overview of:

- Logged file events
- Alert log entries
- Recorded incidents
- Simulated response actions
- System configuration
- Incident severity
- Recent file activity

# 7. Project Configuration

The project uses `config.yaml` to maintain application settings.

Important settings include:

| Setting | Configured Value |
|---|---|
| Environment | Development |
| Simulation mode | Enabled |
| Monitoring directory | data/sandbox |
| Recursive monitoring | Enabled |
| Detection window | 60 seconds |
| Modified-file threshold | 20 events |
| High entropy threshold | 7.2 |

The configuration allows important monitoring and detection parameters to be changed without modifying the main application code.

# 8. Implementation

The project was implemented using a modular Python structure.

The main components are:

- `app/core/config.py` — Loads application configuration.
- `app/core/entropy.py` — Calculates Shannon entropy.
- `app/core/file_monitor.py` — Monitors file activity and coordinates detection and response.
- `app/core/incidents.py` — Creates and stores incident records.
- `app/core/logging_config.py` — Configures application logs.
- `app/core/response.py` — Simulates quarantine actions.
- `app/detectors/rules.py` — Implements rule-based activity detection.
- `app/dashboard/dashboard.py` — Provides the Streamlit dashboard.

The application uses a virtual environment to manage its Python dependencies.

# 9. Testing and Results

Automated testing was performed using Pytest.

The final test execution command was:

`python -m pytest -v`

### 9.1 Test Results

**Total tests collected:** 17  
**Tests passed:** 17  
**Tests failed:** 0  
**Execution time:** 2.62 seconds

### 9.2 Testing Coverage

| Test Module | Tests Passed |
|---|---:|
| Entropy calculation | 4 |
| File monitoring | 2 |
| Incident management | 3 |
| Response management | 4 |
| Detection rules | 4 |
| **Total** | **17** |

### 9.3 Dashboard Verification

The dashboard displayed the following recorded project information during verification:

| Metric | Observed Result |
|---|---:|
| Logged file events | 19 |
| Alert log entries | 3 |
| Recorded incidents | 2 |
| Simulated responses | 1 |

These are observed log counts from the test environment, not performance benchmarks.

### 9.4 Response Verification

The quarantine simulation successfully prepared a response for a sandbox file.

The response record confirmed:
- Action: Quarantine
- Status: Simulated
- Simulation mode: Enabled
- File moved: False

The original file remained unchanged.

# 10. Screenshots and Evidence

Screenshots demonstrating the implementation and testing of the project are maintained in:

`documentation/screenshots/`

The evidence section should include:

1. Python environment and project setup.
2. Project configuration.
3. File monitoring execution.
4. Suspicious activity detection.
5. Incident generation.
6. Simulated quarantine response.
7. Automated test results.
8. Dashboard overview.
9. Dashboard incident history.

Actual screenshots should be inserted or attached before final submission.

# 11. Limitations

The current project is a controlled cybersecurity simulation and has the following limitations:

1. Detection is based on configurable activity thresholds.
2. The current response manager does not perform actual file quarantine.
3. Entropy analysis is implemented as a calculation module and is not independently integrated into the current event-detection decision.
4. The system does not use machine learning.
5. The project has not been validated against real ransomware.
6. The dashboard displays locally recorded application logs and incident records.

These limitations define the current implementation scope.

# 12. Future Scope

Possible future improvements include:

- Integrating entropy analysis into the detection pipeline.
- Adding more advanced behavioural detection rules.
- Introducing a persistent database for incident management.
- Improving dashboard filtering and reporting.
- Adding notifications for detected incidents.
- Supporting configurable monitoring of multiple directories.
- Evaluating detection accuracy using safe, controlled test datasets.

Any actual quarantine functionality would require additional safety controls and testing.

# 13. Conclusion

The Ransomware Detection & Response System demonstrates the implementation of a modular file activity monitoring and incident response simulation using Python.

The project combines file-system monitoring, rule-based detection, entropy calculation, incident recording, logging, simulated quarantine actions, and a visual dashboard.

The application was validated using an automated test suite, with all 17 tests passing.

This project provided practical experience with Python development, cybersecurity monitoring concepts, event handling, testing, logging, and dashboard development.

# 14. References

- Python Documentation — https://docs.python.org/3/
- Watchdog Documentation — https://python-watchdog.readthedocs.io/
- Streamlit Documentation — https://docs.streamlit.io/
- Pytest Documentation — https://docs.pytest.org/
- PyYAML Documentation — https://pyyaml.org/wiki/PyYAMLDocumentation
- Loguru Documentation — https://loguru.readthedocs.io/

---

**Project Title:** Ransomware Detection & Response System  
**Project Code:** PROJ-RANS-260629  
**Internship Domain:** Cybersecuritysaved
