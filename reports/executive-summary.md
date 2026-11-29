# Executive Summary

## Project overview

This project built a detection engineering lab to develop, validate, and document security detections using both mock telemetry and real Windows event telemetry.

The project includes Sigma-style detection rules, automated tests, real-telemetry validation scripts, threat hunts, incident case reports, incident-response playbooks, and IOC research notes.

## Key outcomes

| Deliverable | Result |
|---|---|
| Sigma-style detection rules | Created and maintained a library of detection rules |
| Automated testing | Reached 64 passing automated tests |
| Real-telemetry validation | Validated detections using EVTX-ATTACK-SAMPLES telemetry |
| Threat hunting | Completed two threat hunts |
| Incident case reports | Completed two incident case reports |
| Incident-response playbooks | Completed three incident-response playbooks |
| IOC research | Documented indicators observed in validated telemetry |
| ATT&CK coverage | Mapped detections to relevant ATT&CK techniques |

## Real-telemetry detections

The project validated detections using real EVTX telemetry from the EVTX-ATTACK-SAMPLES dataset.

| Detection | Real telemetry sample | Evidence | Result |
|---|---|---|---|
| Security log clearing | `data/raw/kerberos_pwd_spray_4771.evtx` | Event ID `1102` | Confirmed |
| Password spraying | `data/raw/kerberos_pwd_spray_4771.evtx` | Event ID `4768` Kerberos pre-authentication failures | Confirmed |
| Kerberos pre-authentication failures | `data/raw/kerberos_pwd_spray_4771.evtx` | Two Event ID `4771` events from `172.16.66.1` | Confirmed |
| JScript ZIP creation and credential manager use | `data/raw/sysmon_zipexec.evtx` | Sysmon Event IDs `1` and `11`; `cscript.exe`, `lync.zip`, and `cmdkey.exe` ZipFolder use | Confirmed |

## Threat hunts

Two threat hunts were completed using validated real-telemetry evidence.

| Threat hunt | Finding | Result |
|---|---|---|
| Kerberos password spraying | Two Kerberos pre-authentication failures from `172.16.66.1` targeting `Administrator` and `backdoor` | Potential password spraying detected |
| JScript ZIP creation and credential manager use | JScript execution, ZIP creation in Temp, and Windows Shell ZipFolder protocol use | Potential JScript-based ZIP staging activity detected |

## Incident case reports

Two incident case reports were completed based on validated telemetry.

| Incident case | Assessment | Recommended response |
|---|---|---|
| Kerberos password spraying | Potential password-spraying activity | Review source IP activity, affected accounts, and successful logons; contain and reset credentials if needed |
| JScript ZIP creation and credential manager use | Potential JScript-based ZIP staging activity | Review JScript and ZIP activity, preserve evidence, and isolate the endpoint if malicious activity is confirmed |

## Incident-response playbooks

Three incident-response playbooks were created.

| Playbook | Purpose |
|---|---|
| Kerberos password spraying | Respond to repeated Kerberos pre-authentication failures from a single source |
| JScript ZIP creation and credential manager use | Respond to potential JScript-based archive staging activity |
| Suspicious service installation | Respond to potential service-based persistence or privilege escalation |

## ATT&CK coverage

The project mapped detection coverage to ATT&CK techniques including:

- `T1110` Brute Force
- `T1110.003` Password Spraying
- `T1078` Valid Accounts
- `T1070.001` Clear Windows Event Logs
- `T1059.007` JavaScript/JScript
- `T1105` Ingress Tool Transfer

The full mapping is maintained in:

```text
docs/attack-coverage-matrix.csv
```

## Testing results

```text
64 passed
```

## Conclusion

The project successfully built a detection engineering lab with real-telemetry validation, threat hunting, incident documentation, response playbooks, and IOC research. The completed work provides a foundation for continued detection coverage expansion and operational security monitoring.