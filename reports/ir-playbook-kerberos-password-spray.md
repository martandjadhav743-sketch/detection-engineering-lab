# Incident-Response Playbook: Kerberos Password Spraying

## Purpose

This playbook provides response steps for a potential Kerberos password-spraying incident involving repeated Kerberos pre-authentication failures from a single source IP address.

## Scope

This playbook applies to Windows Kerberos authentication events, especially Event ID `4771` Kerberos pre-authentication failure events.

## Trigger condition

Activate this playbook when a source IP address generates two or more Kerberos pre-authentication failure events against multiple user accounts.

## Initial assessment

1. Confirm the source IP address, targeted accounts, event count, and time range.
2. Review Event ID `4771` records for Kerberos status `0x00000018`.
3. Determine whether the source IP address is known, authorized, or unexpected.
4. Review whether the targeted accounts are privileged, service accounts, or high-value accounts.
5. Check for successful logon events involving the same accounts after the failed attempts.

## Containment

1. Block or restrict the source IP address if it is confirmed to be unauthorized.
2. Disable or restrict access for affected privileged accounts if compromise is suspected.
3. Require password resets for targeted accounts if unauthorized access is likely.
4. Apply conditional-access or network restrictions to limit further authentication attempts.
5. Preserve relevant authentication logs before taking disruptive actions.

## Investigation

1. Review all authentication activity from the source IP address.
2. Identify every account targeted by the source IP address.
3. Compare failed authentication attempts with successful logon events.
4. Review logon locations, source workstations, and account usage patterns.
5. Check for unusual privilege use, account changes, or new authentication activity.
6. Determine whether any targeted account was successfully accessed.

## Eradication

1. Remove unauthorized access paths or blocked source IP addresses from the environment.
2. Reset passwords for affected accounts if compromise is confirmed or strongly suspected.
3. Revoke active sessions or tokens for affected accounts if supported by the environment.
4. Remove unauthorized accounts, credentials, or persistence mechanisms if discovered.

## Recovery

1. Restore normal access for legitimate users after confirming that the threat has been contained.
2. Monitor affected accounts for repeated authentication failures or unusual logon activity.
3. Verify that security controls remain active after the incident.
4. Document the final incident status and lessons learned.

## Evidence to preserve

- Event ID `4771` Kerberos pre-authentication failure events
- Source IP addresses and targeted account names
- Successful and failed logon events for affected accounts
- Network or firewall logs related to the source IP address
- Account-change and privilege-assignment events
- Screenshots or exported evidence showing the detection and validation results

## Escalation criteria

Escalate the incident if any of the following are true:

- A targeted privileged account has a successful logon after the failed attempts.
- The source IP address is unknown or external.
- Multiple accounts are targeted in a short time period.
- Account changes, privilege assignments, or suspicious persistence activity are found.
- The activity continues after initial containment steps.