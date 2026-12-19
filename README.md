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
## Practical Evidence

### 1. Splunk SOC Monitoring Dashboard

Windows authentication monitoring, failed login detection,
and possible account compromise detection.

![Splunk Dashboard](Screenshot%202026-12-19%20225322.png)

### 2. Python SOAR Automation

Alert correlation, IP classification, risk scoring,
and automated incident report generation.

![SOAR Output](Screenshot%202026-12-19%20225938.png)

### 3. AI-Assisted Investigation

Gemini AI analyzes incident evidence and provides
investigation and response recommendations.

![AI Investigation](Screenshot%202026-12-19%20230923.png)

### 4. Human Analyst Incident Closure

Human validation, final risk assessment, and incident closure.

![Incident Closure](Screenshot%202026-12-19%20231051.png)

## Project Results

- 12 Windows authentication events analyzed.
- 7 failed and 5 successful authentication events.
- 5 related high-severity detection matches.
- 5 detection matches consolidated into 1 investigation.
- 80% reduction in investigation items for this lab dataset.
- AI-assisted investigation report generation.
- Human-validated incident closure.

## Limitations

- Offline CSV-based log ingestion.
- Manual execution of the automation pipeline.
- Custom rule-based risk scoring.
- AI recommendations require human validation.
- Automatic containment is disabled.
Aspiring SOC Analyst | Blue Team | Security Automation | AI-Assisted Cybersecurity
