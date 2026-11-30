# Ransomware Detection & Response System (RDRS)

**Project Code:** PROJ-RANS-260629  
**Domain:** Cybersecurity  
**Environment:** Python 3.12  
**Status:** Implemented and tested

## 1. Project Overview

The Ransomware Detection and Response System (RDRS) is a Python-based cybersecurity project designed to monitor file activity, identify suspicious behaviour, generate security alerts, record incidents, and simulate response actions.

The system uses a controlled sandbox directory for testing file activity safely.

## 2. Project Objectives

- Monitor file-system activity.
- Detect unusually rapid file operations.
- Calculate file entropy to help identify potentially encrypted data.
- Generate alerts when suspicious activity reaches configured thresholds.
- Record security incidents.
- Simulate quarantine actions.
- Display monitoring and incident information through a dashboard.

## 3. Technologies Used

- Python 3.12
- Watchdog – file-system monitoring
- Streamlit – dashboard
- Pandas – dashboard data handling
- PyYAML – configuration management
- Loguru – application logging
- Pytest – automated testing

## 4. System Architecture

The project is organised into the following components:

| Component | Responsibility |
|---|---|
| File Monitor | Observes file-system events |
| Activity Detector | Identifies rapid file activity |
| Entropy Calculator | Calculates Shannon entropy |
| Incident Store | Records detected incidents |
| Response Manager | Simulates quarantine actions |
| Logging System | Maintains application logs |
| Streamlit Dashboard | Displays project activity and incidents |

## 5. Project Structure

```text
rdrs/
│
├── app/
│   ├── api/
│   ├── core/
│   │   ├── config.py
│   │   ├── entropy.py
│   │   ├── file_monitor.py
│   │   ├── incidents.py
│   │   ├── logging_config.py
│   │   └── response.py
│   │
│   ├── dashboard/
│   │   └── dashboard.py
│   │
│   ├── database/
│   └── detectors/
│       └── rules.py
│
├── config.yaml
├── data/
│   ├── sandbox/
│   └── quarantine/
│
├── logs/
├── tests/
├── test_alert.py
└── README.md
```

## 6. Installation

### Requirements

- Python 3.12 or later
- Visual Studio Code or another Python editor
- Windows, Linux, or macOS

### Step 1: Clone the repository

```bash
git clone https://github.com/Rajhub22/ransomware-detection-response-system.git
cd rdrs
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install watchdog loguru pyyaml pytest streamlit pandas
```

## 7. Configuration

The system settings are maintained in `config.yaml`.

Important configuration values include:

- Simulation mode: Enabled
- Monitoring directory: `data/sandbox`
- Recursive monitoring: Enabled
- Detection window: 60 seconds
- Modified-file activity threshold: 20 events
- High entropy threshold: 7.2 bits per byte

These values can be adjusted for controlled testing.

## 8. Running the Dashboard

From the project root, run:

```bash
python -m streamlit run app/dashboard/dashboard.py
```

Open the local address displayed in the terminal, normally:

```text
http://localhost:8501
```

The dashboard displays logged file events, alert entries, recorded incidents, simulated responses, and system configuration.

## 9. Testing

Run the automated test suite:

```bash
python -m pytest -v
```

### Test Results

**17 tests passed successfully.**

The test suite covers:

- Entropy calculations
- File-monitor event handling
- Incident creation and storage
- Simulated quarantine behaviour
- Suspicious activity detection

## 10. Safety and Limitations

This project is configured to operate in simulation mode.

- Monitoring and testing use a controlled sandbox.
- Quarantine actions are simulated.
- Original files are not moved or modified by the response manager.
- Actual ransomware execution and real-world containment are not implemented.
- Detection is based on configured rules and thresholds, not a complete commercial ransomware detection engine.

Only use controlled test files and authorised environments.

## 11. Conclusion

RDRS demonstrates a modular approach to file activity monitoring, suspicious activity detection, incident recording, security logging, and simulated incident response.

The project provides practical exposure to Python programming, cybersecurity monitoring concepts, automated testing, and dashboard development.

---

**Project:** Ransomware Detection & Response System  
**Project Code:** PROJ-RANS-260629  
**Domain:** Cybersecurity
