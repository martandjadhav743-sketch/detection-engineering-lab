# Detection Engineering & Threat Hunting Lab

A beginner-friendly, defensive cybersecurity project based on the Cyberion Defense Labs
Detection Engineering & Threat Hunting engagement.

This project develops, validates, and documents security detections using both mock
telemetry and real Windows event telemetry.

## Safety

This project is defensive only.

It does not create, execute, distribute, or encourage malware, exploits, credential theft,
network attacks, ransomware, or any harmful activity. Real telemetry is used from the
public EVTX-ATTACK-SAMPLES dataset for detection validation and analysis practice.

## Project structure

- `src/` — Python analysis and rule-testing code
- `data/` — mock telemetry and real EVTX telemetry samples
- `docs/` — methodology, data dictionary, ATT&CK coverage, and supporting documentation
- `rules/` — Sigma-style detection rules
- `reports/` — validation, threat hunt, incident, IOC, executive, methodology, and presentation reports
- `screenshots/` — project evidence screenshots
- `tests/` — automated tests

## Status

The project includes:

- 23 Sigma-style detection rules
- 66 passing automated tests
- Four real-telemetry validation reports
- Two threat hunts
- Two incident case reports
- Three incident-response playbooks
- IOC research notes
- An executive summary
- A methodology document
- A final presentation
- Coverage for 20 unique MITRE ATT&CK techniques

See `PROGRESS.md` for the current project status.

## How to run

1. Open Command Prompt or PowerShell.
2. Go to the project folder:

```powershell
cd C:\Users\marta\Desktop\detection-engineering-lab
```

3. Activate the virtual environment:

```powershell
.venv\Scripts\activate
```

4. Install the project and development dependencies:

```powershell
pip install -e .[dev]
```

5. Run the automated tests:

```powershell
pytest
```

## Current analysis features

- Loads mock Windows Security-style authentication events
- Counts events by type
- Counts failed logons by source IP
- Identifies source IPs with repeated failed logons
- Detects password spraying patterns
- Detects successful logons from unfamiliar source IP addresses
- Detects successful logons from unknown workstations
- Detects suspicious Windows service installations
- Validates detections against real EVTX telemetry
- Provides Sigma-style detection rules mapped to MITRE ATT&CK
- Provides automated tests for rules and detection logic
- Tracks detection coverage in `docs/attack-coverage-matrix.csv`

## Real-telemetry validation

The project validates detections using real EVTX telemetry from the EVTX-ATTACK-SAMPLES dataset.

Validated detection areas include:

- Security log clearing
- Kerberos password spraying
- Kerberos pre-authentication failures
- JScript ZIP creation and credential manager use
- A real-telemetry validation matrix documenting validation status and telemetry requirements for all Sigma rules
## Reports

The `reports/` directory contains:

- Real-telemetry validation reports
- Threat hunt reports
- Incident case reports
- Incident-response playbooks
- IOC research notes
- Executive summary
- Methodology document
- Final presentation