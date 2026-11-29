# Real-Telemetry Validation Matrix

## Purpose

This matrix records the real-telemetry validation status for every Sigma detection rule in the project. Rules marked `Validated` were tested against a real EVTX sample. Rules marked `No suitable real telemetry sample available` require an appropriate real-world EVTX sample before end-to-end validation can be completed.

## Validation status

| Rule file | ATT&CK technique | Validation status | Real telemetry source | Notes |
|---|---|---|---|---|
| `account_lockout.yml` | T1078 | No suitable real telemetry sample available | Not available | Requires a real Windows Security EVTX sample containing Event ID 4740 |
| `account_lockout_after_repeated_failures.yml` | T1110 | No suitable real telemetry sample available | Not available | Requires correlated real Event ID 4625 and Event ID 4740 telemetry |
| `kerberos_preauth_failure_from_single_source.yml` | T1110.003 | Validated | `data/raw/kerberos_pwd_spray_4771.evtx` | Validated against real Kerberos pre-authentication failure events |
| `multiple_suspicious_processes_from_temp.yml` | T1059 | No suitable real telemetry sample available | Not available | Requires real Sysmon telemetry with multiple Temp-directory process executions |
| `password_spraying_multiple_accounts.yml` | T1110.003 | Validated | `data/raw/kerberos_pwd_spray_4768.evtx` | Validated against real Kerberos authentication failures targeting multiple accounts |
| `privileged_logon.yml` | T1078 | No suitable real telemetry sample available | Not available | Requires a real Windows Security EVTX sample containing Event ID 4672 |
| `repeated_failed_logons.yml` | T1110 | No suitable real telemetry sample available | Not available | Requires real Windows Security EVTX telemetry with repeated Event ID 4625 failures |
| `security_log_cleared.yml` | T1070.001 | Validated | `data/raw/security_log_cleared_1102.evtx` | Validated against a real Windows Security EVTX sample containing Event ID 1102 |
| `successful_logon_after_failed_logons.yml` | T1078 | No suitable real telemetry sample available | Not available | Requires correlated real Event ID 4625 and Event ID 4624 telemetry |
| `successful_logon_from_unfamiliar_source.yml` | T1078 | No suitable real telemetry sample available | Not available | Requires real Event ID 4624 telemetry with source-IP history |
| `successful_logon_from_unknown_workstation.yml` | T1078 | No suitable real telemetry sample available | Not available | Requires real Event ID 4624 telemetry with workstation-name context |
| `suspicious_account_creation.yml` | T1136.001 | No suitable real telemetry sample available | Not available | Requires a real Windows Security EVTX sample containing Event ID 4720 |
| `suspicious_defender_exclusion.yml` | T1562.001 | No suitable real telemetry sample available | Not available | Requires real process-creation telemetry showing Microsoft Defender exclusion activity |
| `suspicious_executable_from_downloads.yml` | T1204.002 | No suitable real telemetry sample available | Not available | Requires real Sysmon telemetry showing executable creation or execution from Downloads |
| `suspicious_jscript_zip_creation_cmdkey.yml` | T1059.007, T1105 | Validated | `data/raw/sysmon_zipexec.evtx` | Validated against real Sysmon JScript, ZIP-creation, and ZipFolder telemetry |
| `suspicious_lsass_access.yml` | T1003.001 | No suitable real telemetry sample available | Not available | Requires real Sysmon telemetry showing process access to LSASS |
| `suspicious_powershell_download.yml` | T1059.001, T1105 | No suitable real telemetry sample available | Not available | Requires real PowerShell process-creation telemetry with download activity |
| `suspicious_rdp_logon.yml` | T1021.001 | No suitable real telemetry sample available | Not available | Requires real Windows Security EVTX telemetry containing RDP logon activity |
| `suspicious_registry_run_key_creation.yml` | T1547.001 | No suitable real telemetry sample available | Not available | Requires real Sysmon or Windows Security telemetry showing Registry Run-key modification |
| `suspicious_rundll32_execution.yml` | T1218.011 | No suitable real telemetry sample available | Not available | Requires real Sysmon telemetry showing suspicious Rundll32 execution |
| `suspicious_scheduled_task_creation.yml` | T1053.005 | No suitable real telemetry sample available | Not available | Requires real process-creation telemetry showing scheduled-task creation |
| `suspicious_service_installation.yml` | T1543.003 | No suitable real telemetry sample available | Not available | Requires real Windows Security or Sysmon telemetry showing service installation |
| `suspicious_wmi_execution.yml` | T1047 | No suitable real telemetry sample available | Not available | Requires real process-creation telemetry showing WMI-based execution |

## Validation summary

- Validated against real telemetry: 4 rules
- Awaiting suitable real telemetry: 19 rules
- Total Sigma rules: 23 rules

## Next validation priorities

1. Obtain real Windows Security EVTX samples for authentication, account-management, service-installation, and defense-evasion rules.
2. Obtain real Sysmon EVTX samples for process-creation, file-creation, Registry, and LSASS-access rules.
3. Validate each remaining rule against an appropriate real sample.
4. Update this matrix after each validation pass.
5. Add a real-telemetry validation report for every rule that becomes validated.

## Conclusion

Four detection rules have been validated against real EVTX telemetry. The remaining rules are documented with the specific real-telemetry requirements needed to complete validation.