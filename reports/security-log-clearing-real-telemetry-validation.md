# Security Log Clearing Real-Telemetry Validation

## Objective

Validate the Windows Security log-clearing detection rule against real Windows Security telemetry from the EVTX-ATTACK-SAMPLES dataset.

## Dataset

**Dataset:** EVTX-ATTACK-SAMPLES

**Sample:** `Credential Access/kerberos_pwd_spray_4771.evtx`

**Local file:** `data/raw/kerberos_pwd_spray_4771.evtx`

**Primary event ID:** 1102

**MITRE ATT&CK technique:** T1070.001 — Clear Windows Event Logs

## Detection rule

**Rule:** `rules/security_log_cleared.yml`

**Rule ID:** `f4c8b2e9-63d7-4a15-8e92-7b1d5c4a6f83`

**Detection logic:**

The rule detects Event ID `1102`, which indicates that the Windows Security event log was cleared.

## Validation method

The EVTX sample was inspected using `src/inspect_evtx.py`.

The inspection identified one Event ID `1102` event in the Security channel.

## Evidence

The sample contains the following relevant event fields:

| Field | Value |
|---|---|
| Event ID | `1102` |
| Channel | `Security` |
| Computer | `01566s-win16-ir.threebeesco.com` |
| Subject user | `a-jbrown` |
| Subject domain | `3B` |
| Event time | `2020-07-22 20:29:27 UTC` |

## Conclusion

**Classification:** Confirmed Security log-clearing event in the sample telemetry.

The detection rule successfully matches the Event ID `1102` event present in the real EVTX sample.

## False-positive considerations

Legitimate activity that could trigger this detection includes:

- Authorized log rotation or maintenance
- Administrators clearing logs during approved incident response
- System cleanup activities

In a production environment, analysts should review the account that cleared the log, the timing of the activity, surrounding events, and change-management records before treating the event as malicious.

## Coverage matrix update

The ATT&CK technique `T1070.001 — Clear Windows Event Logs` is now validated against real telemetry using rule ID:

```text
f4c8b2e9-63d7-4a15-8e92-7b1d5c4a6f83
```