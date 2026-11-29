# Incident-Response Playbook: JScript ZIP Creation and Credential Manager Use

## Purpose

This playbook provides response steps for a potential JScript-based archive staging incident involving `cscript.exe`, ZIP file creation in a user Temp directory, and use of the Windows Shell ZipFolder protocol.

## Scope

This playbook applies to Windows Sysmon process-creation and file-create events involving JScript execution, ZIP archives, and `cmdkey.exe`.

## Trigger condition

Activate this playbook when Sysmon telemetry shows all of the following:

1. `cscript.exe` executed with the `//e:jscript` argument.
2. A `.zip` file was created in a user Temp directory.
3. `cmdkey.exe` used the `Microsoft_Windows_Shell_ZipFolder` protocol.

## Initial assessment

1. Confirm the `cscript.exe` command line, parent process, user, and endpoint.
2. Identify the ZIP file name, creation location, and creation time.
3. Review the `cmdkey.exe` command line and determine whether credentials were stored or accessed.
4. Determine whether the ZIP archive was downloaded, created locally, or extracted from another location.
5. Review process activity before and after the ZIP archive was created.

## Containment

1. Isolate the endpoint if malicious JScript execution or unauthorized archive activity is confirmed.
2. Block execution of the suspicious JScript file or script location if appropriate.
3. Prevent further access to the ZIP archive if it is confirmed to be malicious.
4. Revoke or rotate credentials if `cmdkey.exe` stored sensitive credentials.
5. Preserve Sysmon events, process activity, and ZIP file metadata before removing files.

## Investigation

1. Review the complete command line used to execute `cscript.exe`.
2. Identify the JScript file and determine whether it is known, authorized, or malicious.
3. Review the contents and metadata of the ZIP archive.
4. Identify the source of the ZIP archive and any files extracted from it.
5. Review subsequent process creations, network connections, and file activity.
6. Determine whether sensitive data or credentials were accessed, copied, or transmitted.

## Eradication

1. Remove or quarantine the malicious JScript file and ZIP archive if confirmed malicious.
2. Remove unauthorized persistence mechanisms, scheduled tasks, or startup entries if discovered.
3. Remove unauthorized credentials stored by `cmdkey.exe`.
4. Block the source location or command line pattern if it is confirmed to be malicious.

## Recovery

1. Restore the endpoint to a known-good state after confirming that malicious activity has been removed.
2. Reset affected credentials if compromise is confirmed or strongly suspected.
3. Monitor the endpoint for repeated JScript execution, ZIP creation, or credential-manager activity.
4. Verify that security controls remain active after the incident.
5. Document the final incident status and lessons learned.

## Evidence to preserve

- Sysmon Event ID `1` process-creation events for `cscript.exe` and `cmdkey.exe`
- Sysmon Event ID `11` file-create events for the ZIP archive
- Full command lines, parent processes, user accounts, and endpoint names
- ZIP file metadata and file contents, if safely available
- Network connection and file activity logs
- Screenshots or exported evidence showing the detection and validation results

## Escalation criteria

Escalate the incident if any of the following are true:

- The JScript file is confirmed malicious or unauthorized.
- The ZIP archive contains malware, sensitive data, or unauthorized tools.
- `cmdkey.exe` stored credentials or accessed sensitive material.
- The activity is followed by suspicious process execution, network connections, or persistence.
- The endpoint shows signs of compromise or unauthorized access.