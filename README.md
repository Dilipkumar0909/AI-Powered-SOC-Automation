# AI-Powered SOC Alert Triage and Incident Response Automation

## Project Overview

A practical Security Operations Center (SOC) home lab demonstrating authentication threat detection, SOAR automation, AI-assisted investigation, and human analyst validation.

## Technologies Used

- Splunk SIEM
- Windows Security Event Logs
- Python
- Gemini AI API
- MITRE ATT&CK Framework
- SOAR Playbook Automation

## Project Workflow

Windows Security Logs → Splunk SIEM → Threat Detection → Python SOAR → Gemini AI → Human Validation → Incident Closure

## Detection Use Cases

- Repeated failed authentication attempts
- Successful authentication following repeated failures
- Potential brute-force activity
- MITRE ATT&CK T1110.001 – Password Guessing

## Practical Results

| Metric | Result |
|---|---:|
| Total authentication events | 12 |
| Failed authentication events | 7 |
| Successful authentication events | 5 |
| Medium-severity detection matches | 4 |
| High-severity detection matches | 5 |
| Grouped investigations | 1 |
| Initial automated risk score | 70/100 |

## SOAR Capabilities

- Alert grouping
- IP address enrichment
- Rule-based risk scoring
- Severity classification
- Automated incident reporting

## AI Capabilities

- Incident summarization
- Suspicious indicator identification
- MITRE ATT&CK mapping
- Contextual threat assessment
- Investigation recommendations

## Human Analyst Validation

AI-generated findings were reviewed against original security evidence. Incorrect event interpretation and unsupported attack classifications were identified and corrected.

Final classification: Benign Positive – Authorized Security Simulation.

## Project Limitations

This project is an offline, CSV-based SOC automation prototype. Live ingestion, continuous monitoring and automated containment are not implemented.

## Security and Ethics

All testing was performed in an authorized home lab. API credentials are managed through environment variables. Disruptive response actions require human approval.

## Author

Dilip Kumar

Aspiring SOC Analyst | Blue Team | Security Automation | AI-Assisted Cybersecurity
