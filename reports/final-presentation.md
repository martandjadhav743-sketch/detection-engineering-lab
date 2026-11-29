# Detection Engineering Lab: Final Presentation

## Slide 1: Title

# Detection Engineering Lab

## Building, Validating, and Documenting Security Detections

**Project status:** Complete  
**Automated tests:** 64 passing  
**Sigma-style rules:** 23  
**ATT&CK techniques covered:** 20  

---

## Slide 2: Project objective

# Project objective

The project built a detection engineering lab to develop, validate, and document security detections using both mock telemetry and real Windows event telemetry.

The project includes:

- Sigma-style detection rules
- Automated tests
- Real-telemetry validation
- Threat hunts
- Incident case reports
- Incident-response playbooks
- IOC research
- ATT&CK coverage documentation

---

## Slide 3: Methodology

# Methodology

The project followed a repeatable detection engineering process:

1. Identify a security-relevant behavior or attack technique.
2. Define a detection hypothesis.
3. Create a Sigma-style detection rule.
4. Validate the rule against telemetry.
5. Add automated tests.
6. Document findings and response guidance.
7. Map coverage to MITRE ATT&CK.

---

## Slide 4: Project deliverables

# Project deliverables

| Deliverable | Result |
|---|---|
| Sigma-style rules | 23 rules |
| Automated tests | 64 passing tests |
| Real-telemetry validation | Four real EVTX samples validated |
| Threat hunts | Two completed |
| Incident case reports | Two completed |
| Incident-response playbooks | Three completed |
| IOC research | Completed |
| ATT&CK coverage | 20 unique techniques |

---

## Slide 5: Real-telemetry validation

# Real-telemetry validation

The project validated detections using real EVTX telemetry from the EVTX-ATTACK-SAMPLES dataset.

| Detection | Evidence | Result |
|---|---|---|
| Security log clearing | Event ID `1102` | Confirmed |
| Password spraying | Event ID `4768` Kerberos pre-authentication failures | Confirmed |
| Kerberos pre-authentication failures | Two Event ID `4771` events from `172.16.66.1` | Confirmed |
| JScript ZIP creation and credential manager use | Sysmon Event IDs `1` and `11`; `cscript.exe`, `lync.zip`, and `cmdkey.exe` ZipFolder use | Confirmed |

---

## Slide 6: Threat hunts

# Threat hunts

Two threat hunts were completed using validated real-telemetry evidence.

| Threat hunt | Finding | Result |
|---|---|---|
| Kerberos password spraying | Two Kerberos pre-authentication failures from `172.16.66.1` targeting `Administrator` and `backdoor` | Potential password spraying detected |
| JScript ZIP creation and credential manager use | JScript execution, ZIP creation in Temp, and Windows Shell ZipFolder protocol use | Potential JScript-based ZIP staging activity detected |

---

## Slide 7: Incident response

# Incident response

Two incident case reports and three incident-response playbooks were completed.

| Deliverable | Focus |
|---|---|
| Kerberos password spraying incident case | Potential password-spraying activity |
| JScript ZIP creation and credential manager use incident case | Potential JScript-based ZIP staging activity |
| Kerberos password spraying playbook | Response to repeated Kerberos pre-authentication failures |
| JScript ZIP creation and credential manager use playbook | Response to potential archive staging activity |
| Suspicious service installation playbook | Response to potential service-based persistence or privilege escalation |

---

## Slide 8: ATT&CK coverage

# ATT&CK coverage

The project mapped detection coverage to 20 unique MITRE ATT&CK techniques.

| Tactic | Techniques covered |
|---|---|
| Initial Access | `T1078` |
| Execution | `T1059`, `T1059.001`, `T1059.003`, `T1059.007`, `T1047`, `T1204.002` |
| Persistence | `T1053.005`, `T1136.001`, `T1098`, `T1547.001` |
| Privilege Escalation | `T1078` |
| Defense Evasion | `T1078`, `T1070.001`, `T1027`, `T1218.011`, `T1562.001` |
| Credential Access | `T1110`, `T1110.003`, `T1003.001` |
| Discovery | Not currently covered |
| Lateral Movement | `T1021.001` |
| Command and Control | `T1105` |

---

## Slide 9: Detection coverage examples

# Detection coverage examples

| Detection area | Example technique | Detection approach |
|---|---|---|
| Password spraying | `T1110.003` | Detects repeated Kerberos authentication failures from one source |
| Log clearing | `T1070.001` | Detects Security log clearing using Event ID `1102` |
| JScript execution | `T1059.007` | Detects `cscript.exe` executing JScript |
| PowerShell download | `T1059.001` | Detects PowerShell download cmdlets and inline execution |
| Scheduled task creation | `T1053.005` | Detects `schtasks.exe` task creation |
| LSASS access | `T1003.001` | Detects suspicious access to LSASS |
| RDP logon | `T1021.001` | Detects successful Remote Desktop Protocol logons |
| Defender exclusion | `T1562.001` | Detects attempts to add Defender exclusions |

---

## Slide 10: Quality controls

# Quality controls

The project used the following quality controls:

- Detection logic was based on fields observed in real telemetry.
- Validation scripts confirmed expected evidence before detections were documented.
- Automated tests verified rule structure and detection logic.
- Threat hunts, incident cases, and playbooks were tied to validated telemetry.
- IOC notes included context and confidence levels.
- ATT&CK coverage was mapped to supporting rule IDs.

---

## Slide 11: Results

# Results

The project successfully built a detection engineering lab with:

- 23 Sigma-style detection rules
- 64 passing automated tests
- Four validated real-telemetry detections
- Two completed threat hunts
- Two completed incident case reports
- Three incident-response playbooks
- IOC research documentation
- 20 unique ATT&CK techniques covered

---

## Slide 12: Conclusion

# Conclusion

The project demonstrates a complete detection engineering workflow: detection development, real-telemetry validation, automated testing, threat hunting, incident documentation, response planning, IOC research, and ATT&CK mapping.

The completed work provides a foundation for continued detection coverage expansion and operational security monitoring.