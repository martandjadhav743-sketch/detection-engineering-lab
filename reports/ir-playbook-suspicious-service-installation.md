# Incident-Response Playbook: Suspicious Service Installation

## Purpose

This playbook provides response steps for a potential persistence incident involving the installation or modification of a suspicious Windows service.

## Scope

This playbook applies to Windows service installation and modification activity that may be used to establish persistence, execute malicious code, or escalate privileges.

## Trigger condition

Activate this playbook when telemetry shows a suspicious service installation, especially when the service binary is located in a user-writable directory, uses an unusual name, or is installed by an unexpected parent process.

## Initial assessment

1. Identify the service name, display name, binary path, and service type.
2. Identify the account that installed or modified the service.
3. Review the parent process and complete command line used to create the service.
4. Determine whether the service binary is signed, known, or located in an unexpected directory.
5. Check whether the service was installed on multiple endpoints or by multiple accounts.

## Containment

1. Stop the suspicious service if it is confirmed to be malicious or unauthorized.
2. Disable the service to prevent it from starting again after a reboot.
3. Isolate the endpoint if the service binary is confirmed malicious or if privilege escalation is suspected.
4. Block execution of the suspicious service binary if appropriate.
5. Preserve service configuration, binary metadata, and related process activity before removing the service.

## Investigation

1. Review the service binary path and determine whether it is legitimate.
2. Check the file hash, digital signature, and publisher of the service binary.
3. Review the service creation time, installing user, and parent process.
4. Identify any files created or modified by the service binary.
5. Review network connections, process creations, and persistence activity associated with the service.
6. Determine whether the service was used to execute unauthorized commands or establish persistence.

## Eradication

1. Remove the malicious or unauthorized service.
2. Remove or quarantine the malicious service binary.
3. Remove related persistence mechanisms, scheduled tasks, or startup entries if discovered.
4. Remove unauthorized accounts, credentials, or privilege assignments if discovered.
5. Block the source location or command line pattern if it is confirmed to be malicious.

## Recovery

1. Restore the endpoint to a known-good state after confirming that malicious activity has been removed.
2. Reset affected credentials if compromise is confirmed or strongly suspected.
3. Monitor the endpoint for repeated service installation or suspicious service activity.
4. Verify that security controls remain active after the incident.
5. Document the final incident status and lessons learned.

## Evidence to preserve

- Service name, display name, binary path, and service type
- Service installation or modification events
- Parent process and command-line information
- Service binary metadata, hash values, and digital-signature information
- Process, network, and file activity associated with the service
- Account and privilege-assignment events
- Screenshots or exported evidence showing the detection and validation results

## Escalation criteria

Escalate the incident if any of the following are true:

- The service binary is confirmed malicious or unauthorized.
- The service was installed by an unexpected user or parent process.
- The service binary is located in a user-writable directory.
- The service is associated with privilege escalation, persistence, or lateral movement.
- The same service or binary appears on multiple endpoints.