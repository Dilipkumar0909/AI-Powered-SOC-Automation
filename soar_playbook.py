
import csv
import ipaddress
from pathlib import Path
from collections import defaultdict

folder = Path(__file__).resolve().parent
csv_file = folder / "soc_alerts.csv"

# Step 1: Read Splunk alerts
with open(csv_file, encoding="utf-8-sig", newline="") as file:
    alerts = list(csv.DictReader(file))

print("Total detection matches:", len(alerts))

# Step 2: Group related alerts
incidents = defaultdict(list)

for alert in alerts:
    key = (
        alert["endpoint"],
        alert["target_user"],
        alert["source_ip"],
        alert["mitre"]
    )
    incidents[key].append(alert)

print("Grouped investigations:", len(incidents))

reports = []

# Step 3: Investigate each group
for key, events in incidents.items():

    endpoint, user, source_ip, mitre = key

    ip = ipaddress.ip_address(source_ip)

    # Step 4: IP enrichment
    if ip.is_loopback:
        ip_type = "Localhost"
    elif ip.is_private:
        ip_type = "Private IP"
    elif ip.is_global:
        ip_type = "Public IP"
    else:
        ip_type = "Special-use IP"

    failures = max(
        int(event["prior_failures"])
        for event in events
    )

    # Step 5: Rule-based risk scoring
    risk_score = 0

    if failures >= 3:
        risk_score += 40

    if len(events) >= 1:
        risk_score += 30

    if ip.is_global:
        risk_score += 20

    if risk_score >= 70:
        severity = "High"
    elif risk_score >= 40:
        severity = "Medium"
    else:
        severity = "Low"

    # Step 6: Generate incident report
    report = f"""
========== SOC INCIDENT REPORT ==========

Endpoint: {endpoint}
Target Account: {user}
Source IP: {source_ip}
IP Classification: {ip_type}

Detection Matches: {len(events)}
Maximum Prior Failures: {failures}
MITRE ATT&CK: {mitre}

Risk Score: {risk_score}/100
Severity: {severity}

Finding:
Successful authentication following
repeated failed login attempts.

Recommended Actions:
1. Verify whether activity was authorized.
2. Review Windows events 4624 and 4625.
3. Validate the source and target account.
4. Escalate if unauthorized activity is found.

Incident Status: Pending Analyst Review
Automatic Response: Disabled

=========================================
"""

    print(report)
    reports.append(report)

# Step 7: Save incident report
report_file = folder / "incident_report.txt"

report_file.write_text(
    "\n".join(reports),
    encoding="utf-8"
)

print("Report saved:", report_file)
