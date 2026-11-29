# JScript ZIP Creation Real-Telemetry Validation

## Detection

The detection identifies JScript execution through `cscript.exe`, creation of a ZIP archive in the user Temp directory, and use of `cmdkey.exe` with the Windows Shell ZipFolder protocol.

## Real telemetry source

```text
data/raw/sysmon_zipexec.evtx
```

## Validation script

```text
src/validate_jscript_zip_creation.py
```

## Sigma rule

```text
rules/suspicious_jscript_zip_creation_cmdkey.yml
```

## Evidence observed

| Condition | Event ID | Evidence |
|---|---:|---|
| JScript execution | 1 | `cscript.exe` was executed with `//e:jscript` |
| ZIP archive creation | 11 | `cscript.exe` created `lync.zip` in `AppData\Local\Temp` |
| Credential Manager use | 1 | `cmdkey.exe` used `Microsoft_Windows_Shell_ZipFolder` |

## Validation result

```text
JScript execution through cscript.exe: True
ZIP creation in user Temp directory: True
cmdkey.exe ZipFolder protocol use: True

VALIDATION PASSED: All expected telemetry conditions were found.
```

## ATT&CK coverage

| Tactic | Technique ID | Technique name |
|---|---|---|
| Execution | T1059.007 | JavaScript/JScript |
| Command and Control | T1105 | Ingress Tool Transfer |

## Conclusion

The Sigma-style detection was validated against real Sysmon EVTX telemetry. The sample contained the expected JScript execution, ZIP creation, and Windows Shell ZipFolder protocol activity.