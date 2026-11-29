# Password Spraying Real-Telemetry Validation

## Objective

Validate the Kerberos password-spraying detection rule against real Windows Security telemetry from the EVTX-ATTACK-SAMPLES dataset.

## Dataset

**Dataset:** EVTX-ATTACK-SAMPLES

**Sample:** `Credential Access/kerberos_pwd_spray_4771.evtx`

**Local file:** `data/raw/kerberos_pwd_spray_4771.evtx`

**Primary event ID:** 4768

**MITRE ATT&CK technique:** T1110.003 — Password Spraying

## Detection rule

**Rule:** `rules/password_spraying_multiple_accounts.yml`

**Rule ID:** `a1b9e4c7-52d8-4b36-9f24-7e6c8d3a5b91`

**Detection logic:**

The rule detects at least three distinct `TargetUserName` values associated with the same `IpAddress` where:

- Event ID is `4768`
- Kerberos `Status` is `0x6`
- Events occur within a five-minute timeframe

## Validation method

The validation script `src/validate_password_spray.py` was used to inspect the real EVTX sample.

The script:

1. Parsed every event record in the EVTX file.
2. Selected Event ID `4768` events.
3. Identified events where `Status` was `0x00000006`.
4. Grouped targeted accounts by source IP address.
5. Counted distinct targeted accounts for each source IP.
6. Compared the result with the rule threshold of at least three accounts.

## Validation result

```text
Password spraying validation
========================================
EVTX file: data/raw/kerberos_pwd_spray_4771.evtx
Matching Event ID 4768 events: 7

Source IP: 172.16.66.1
Distinct targeted accounts: 7
Accounts: HD01, HD02, admin, admin02, bob, svc-01, svc-02
Result: Password spraying pattern detected
```

## Evidence

The sample contains seven Event ID `4768` events with Kerberos pre-authentication failure status `0x00000006`.

All seven events originated from the same source IP address:

```text
172.16.66.1
```

The same source IP targeted seven distinct user accounts:

```text
HD01
HD02
admin
admin02
bob
svc-01
svc-02
```

## Conclusion

**Classification:** Confirmed password-spraying pattern in the sample telemetry.

The detection rule successfully identified the password-spraying pattern because one source IP address targeted seven distinct accounts with Kerberos pre-authentication failures.

## False-positive considerations

Legitimate activity that could produce similar events includes:

- Multiple users mistyping passwords from the same shared system
- A service using an expired or incorrect credential
- A misconfigured application repeatedly attempting authentication
- Authorized penetration testing or security assessment activity

These scenarios should be considered during tuning. In a production environment, additional context such as asset ownership, time of day, account type, and historical activity would be needed before treating an alert as a confirmed incident.

## Coverage matrix update

The ATT&CK technique `T1110.003 — Password Spraying` is now validated against real telemetry using rule ID:

```text
a1b9e4c7-52d8-4b36-9f24-7e6c8d3a5b91
```