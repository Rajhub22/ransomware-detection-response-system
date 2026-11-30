
"""RDRS - Ransomware Detection and Response Dashboard."""

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from app.core.config import PROJECT_ROOT, load_config


st.set_page_config(
    page_title="RDRS Security Dashboard",
    page_icon="🛡️",
    layout="wide",
)

config = load_config()
LOG_DIR = PROJECT_ROOT / config["logging"]["directory"]


def read_log(filename):
    path = LOG_DIR / filename

    if not path.exists():
        return []

    try:
        return path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []


def read_incidents():
    path = LOG_DIR / "incidents.jsonl"
    incidents = []

    if not path.exists():
        return incidents

    try:
        with path.open("r", encoding="utf-8") as file:
            for line in file:
                try:
                    incident = json.loads(line)
                    if isinstance(incident, dict):
                        incidents.append(incident)
                except json.JSONDecodeError:
                    continue
    except OSError:
        pass

    return incidents


system_logs = read_log("system.log")
alert_logs = read_log("alerts.log")
incidents = read_incidents()

file_events = [
    line for line in system_logs
    if "File activity:" in line
]

response_events = [
    line for line in system_logs
    if "RDRS response action:" in line
]

alert_events = [
    line for line in alert_logs
    if "RDRS ALERT:" in line
]


st.title("🛡️ Ransomware Detection & Response System")
st.caption("RDRS | Security Monitoring and Incident Dashboard")

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Logged File Events", len(file_events))
col2.metric("Alert Log Entries", len(alert_events))
col3.metric("Recorded Incidents", len(incidents))
col4.metric("Simulated Responses", len(response_events))

st.markdown("---")

left, right = st.columns(2)

with left:
    st.subheader("⚙️ System Configuration")

    st.write("**Application:**", config["app"]["name"])
    st.write("**Environment:**", config["app"]["environment"])

    simulation = config["app"].get("simulation_mode", True)

    st.write(
        "**Simulation Mode:**",
        "Enabled" if simulation else "Disabled",
    )

    st.write(
        "**Detection Threshold:**",
        config["detection"]["modified_files_threshold"],
        "events",
    )

    st.write(
        "**Detection Window:**",
        config["detection"]["window_seconds"],
        "seconds",
    )

with right:
    st.subheader("🚨 Incident Severity")

    if incidents:
        severity_counts = {}

        for incident in incidents:
            severity = incident.get("severity", "unknown").upper()
            severity_counts[severity] = (
                severity_counts.get(severity, 0) + 1
            )

        severity_df = pd.DataFrame(
            list(severity_counts.items()),
            columns=["Severity", "Incidents"],
        )

        st.bar_chart(severity_df.set_index("Severity"))
    else:
        st.info("No incidents have been recorded yet.")

st.markdown("---")

st.subheader("📋 Incident History")

if incidents:
    incident_rows = []

    for incident in reversed(incidents):
        incident_rows.append({
            "Incident ID": incident.get("incident_id", "N/A"),
            "Timestamp": incident.get("timestamp", "N/A"),
            "Severity": incident.get("severity", "N/A").upper(),
            "Reason": incident.get("reason", "N/A"),
            "Event Count": incident.get("event_count", 0),
            "Status": incident.get("status", "N/A").upper(),
        })

    incident_df = pd.DataFrame(incident_rows)

    st.write(f"Total incidents found: {len(incident_df)}")

    st.dataframe(
        incident_df,
        width="stretch",
        hide_index=True,
    )

    with st.expander("View complete incident records"):
        for incident in reversed(incidents):
            st.json(incident)
else:
    st.info("Incident history is empty. Run a simulation to generate an incident.")

st.markdown("---")

st.subheader("🔒 Quarantine Response Simulation")

if response_events:
    for event in reversed(response_events[-10:]):
        st.code(event, language="text")
else:
    st.info("No quarantine response simulations have been logged yet.")

st.markdown("---")

st.subheader("📁 Recent File Activity")

if file_events:
    for event in reversed(file_events[-15:]):
        st.text(event)
else:
    st.info("No file activity has been logged yet.")

st.markdown("---")

st.caption(
    "RDRS is currently operating in simulation mode. "
    "Quarantine actions are simulated; original files are not moved or modified."
)

if st.button("🔄 Refresh Dashboard"):
    st.rerun()
