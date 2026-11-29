# Detection Engineering Methodology

## Purpose

This document explains the methodology used to develop, validate, and document security detections in the detection engineering lab.

The methodology follows a repeatable process: identify a detection opportunity, define the detection logic, create a Sigma-style rule, validate the rule against telemetry, add automated tests, document findings, and map coverage to MITRE ATT&CK.

## Detection development process

1. Identify a security-relevant behavior or attack technique.
2. Review available telemetry and identify the relevant event IDs and fields.
3. Define a detection hypothesis based on observable activity.
4. Create a Sigma-style rule using fields available in the telemetry.
5. Create a validation script to confirm that the expected telemetry exists.
6. Run the validation script against the relevant EVTX sample.
7. Add automated tests for the Sigma-style rule structure and detection logic.
8. Update the ATT&CK coverage matrix with the technique and supporting rule ID.
9. Update project progress documentation.
10. Create supporting reports, threat hunts, incident cases, or response playbooks when required.

## Telemetry sources

The project used two categories of telemetry:

| Telemetry type | Purpose | Example |
|---|---|---|
| Mock telemetry | Test detection logic and analysis functions in a controlled environment | `data/mock_windows_security_events.csv` |
| Real telemetry | Validate detections against real Windows event samples | `data/raw/*.evtx` |

Real telemetry was obtained from the EVTX-ATTACK-SAMPLES repository. The repository provides Windows event samples associated with specific attack and post-exploitation techniques.

## Real-telemetry validation

Real-telemetry validation was performed by inspecting EVTX files with Python and the `Evtx` library.

For each detection, the validation script checked whether the expected event IDs and fields were present in the sample. A detection was considered validated only when the required evidence was found in the real telemetry.

Examples of validated evidence include:

- Event ID `1102` for Security log clearing
- Event ID `4768` for Kerberos password spraying
- Event ID `4771` for Kerberos pre-authentication failures
- Sysmon Event ID `1` for process creation
- Sysmon Event ID `11` for file creation

## Sigma rule standards

Sigma-style rules were created with the following fields:

- `title`
- `id`
- `status`
- `description`
- `references`
- `author`
- `date`
- `tags`
- `logsource`
- `detection`
- `falsepositives`
- `level`

Each rule includes ATT&CK tags, detection logic, false-positive guidance, and a severity level.

## Automated testing

Automated tests were used to verify that detection rules and analysis functions remain valid as the project evolves.

Tests checked:

- Sigma rule file existence
- Required Sigma rule fields
- ATT&CK tags
- Detection logic
- Rule conditions
- Coverage matrix entries
- Detection functions
- Mock telemetry analysis

The project reached 64 passing automated tests.

## Threat hunting methodology

Threat hunts were based on validated telemetry and followed this structure:

1. Define a hunt objective.
2. State a testable hypothesis.
3. Identify the data source.
4. Define the detection logic.
5. Identify the validation script or evidence.
6. Document findings.
7. Recommend response actions.
8. State the hunt result.

A hunt was considered complete when it included an objective, hypothesis, data source, detection logic, findings, response recommendations, and a conclusion.

## Incident response methodology

Incident case reports and incident-response playbooks were based on validated telemetry and detection findings.

Incident case reports included:

- Incident summary
- Incident details
- Timeline
- Evidence
- Impact assessment
- Recommended actions
- Conclusion

Incident-response playbooks included:

- Purpose
- Scope
- Trigger condition
- Initial assessment
- Containment
- Investigation
- Eradication
- Recovery
- Evidence preservation
- Escalation criteria

## IOC research methodology

IOC research notes documented indicators observed during real-telemetry validation and threat hunting.

Each indicator included:

- Indicator type
- Indicator value
- Investigation context
- Confidence level
- Related detection
- Related ATT&CK technique

Indicators were documented as investigation leads rather than standalone proof of compromise.

## ATT&CK mapping methodology

ATT&CK coverage was documented in:

```text
docs/attack-coverage-matrix.csv
```

Each entry included:

- Tactic
- Technique ID
- Technique name
- Coverage status
- Supporting rule ID
- Notes

Coverage was marked as `Covered` when a supporting detection rule and real-telemetry validation evidence were available.

## Quality controls

The project used the following quality controls:

- Detection logic was based on fields observed in real telemetry.
- Validation scripts confirmed expected evidence before detections were documented.
- Automated tests verified rule structure and detection logic.
- Threat hunts, incident cases, and playbooks were tied to validated telemetry.
- IOC notes included context and confidence levels.
- ATT&CK coverage was mapped to supporting rule IDs.

## Conclusion

This methodology provides a repeatable approach for developing, validating, and documenting detection engineering work. It ensures that detections are grounded in observable telemetry, tested automatically, and documented consistently.