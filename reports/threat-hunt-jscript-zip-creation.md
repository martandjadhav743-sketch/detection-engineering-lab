# Threat Hunt: JScript ZIP Creation and Credential Manager Use

## Objective

Identify potential archive-based execution or staging activity involving JScript execution, ZIP file creation in a user Temp directory, and use of the Windows Shell ZipFolder protocol.

## Hypothesis

An attacker may use `cscript.exe` to execute JScript, create a ZIP archive in a user Temp directory, and use `cmdkey.exe` with the Windows Shell ZipFolder protocol as part of archive-based activity.

## Data source

```text
data/raw/sysmon_zipexec.evtx
```

## Detection logic

The hunt looks for the following Sysmon activity:

1. Event ID `1` process creation events where `cscript.exe` is executed with the `//e:jscript` argument.
2. Event ID `11` file-create events where `cscript.exe` creates a `.zip` file in the user Temp directory.
3. Event ID `1` process creation events where `cmdkey.exe` uses the `Microsoft_Windows_Shell_ZipFolder` protocol.

## Validation script

```text
src/validate_jscript_zip_creation.py
```

## Findings

| Condition | Event ID | Observed evidence |
|---|---:|---|
| JScript execution | 1 | `cscript.exe` executed with `//e:jscript` |
| ZIP creation | 11 | `cscript.exe` created `lync.zip` in `AppData\Local\Temp` |
| ZipFolder protocol use | 1 | `cmdkey.exe` used `Microsoft_Windows_Shell_ZipFolder` |

## Hunt result

```text
Potential JScript-based ZIP staging activity detected
```

## Recommended response

1. Review the full command line and parent process for `cscript.exe`.
2. Identify the origin and contents of the ZIP archive.
3. Determine whether the ZIP file was downloaded, created locally, or extracted from another location.
4. Review subsequent process activity after the ZIP archive was created.
5. Check whether `cmdkey.exe` stored credentials or accessed sensitive material.
6. Isolate the endpoint if malicious JScript execution or unauthorized archive activity is confirmed.
7. Preserve the Sysmon events, ZIP file metadata, and related process activity for investigation.

## Conclusion

The hunt identified the expected JScript execution, ZIP creation in the user Temp directory, and Windows Shell ZipFolder protocol use. This meets the hunt threshold and should be treated as potential archive-based staging activity requiring further investigation.