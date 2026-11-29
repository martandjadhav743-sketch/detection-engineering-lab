# Threat Hunt: Kerberos Password Spraying

## Objective

Identify potential Kerberos password-spraying activity by looking for multiple Kerberos pre-authentication failures from a single source IP address.

## Hypothesis

An attacker may attempt to authenticate against multiple accounts using a small set of common passwords. This activity can generate repeated Kerberos pre-authentication failures from the same source IP address.

## Data source

```text
data/raw/kerberos_pwd_spray_4771.evtx
```

## Detection logic

The hunt looks for Event ID `4771` Kerberos pre-authentication failure events and groups them by source IP address.

A source IP address with two or more Kerberos pre-authentication failures is considered a potential password-spraying candidate.

## Validation script

```text
src/validate_kerberos_preauth_failure.py
```

## Findings

| Source IP | Failed pre-authentication attempts | Targeted accounts |
|---|---:|---|
| 172.16.66.1 | 2 | Administrator, backdoor |

## Observed evidence

- The EVTX sample contains 2 Event ID `4771` Kerberos pre-authentication failure events.
- Both events originated from source IP address `172.16.66.1`.
- The targeted accounts were `Administrator` and `backdoor`.
- Both events used Kerberos status `0x00000018`, which indicates pre-authentication information was invalid.

## Hunt result

```text
Potential Kerberos password spraying detected
```

## Recommended response

1. Review authentication activity from source IP address `172.16.66.1`.
2. Review successful and failed logon activity for the targeted accounts.
3. Check whether either account has unusual privilege use, new logon locations, or suspicious account changes.
4. Block or restrict the source IP address if it is confirmed to be unauthorized.
5. Reset passwords for affected accounts if compromise is suspected.
6. Preserve relevant authentication logs and escalate the finding according to the incident-response process.

## Conclusion

The hunt identified two Kerberos pre-authentication failures from one source IP address targeting two accounts. This meets the hunt threshold and should be treated as a potential password-spraying candidate requiring further investigation.