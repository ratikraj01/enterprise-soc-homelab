# Enterprise SOC Home Lab

Personal defensive-security lab for practicing enterprise telemetry collection, investigation and detection engineering.

## Lab components

| Component | Purpose |
| --- | --- |
| Splunk Enterprise | Central log search and correlation |
| Windows Server / Active Directory | Identity and authentication telemetry |
| Windows workstation | Endpoint event generation |
| Sysmon | Process and network telemetry |
| pfSense | Firewall and network log collection |
| Kali Linux / Atomic Red Team | Authorized lab testing |

## Logical architecture

```mermaid
flowchart LR
  AD[Active Directory] --> S[Splunk]
  W[Windows and Sysmon] --> S
  F[pfSense firewall] --> S
  S --> A[Analyst investigations]
```

## Documentation roadmap

- [ ] Sanitized network topology and log source inventory
- [ ] Telemetry onboarding notes
- [ ] Authentication and process event validation
- [ ] Reproducible detection test results

This repository documents an isolated learning environment, not a production network. No credentials or employer data will be published.
