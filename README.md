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

## Reproducible offline demo

[View the implementation and self-tests](demo.py). Requires Python 3.10+; no third-party packages, external services or API keys.

```bash
python demo.py
python demo.py --self-test
```

**Observed result:** The synthetic pipeline accepts three normalized events (Windows, Sysmon and pfSense), rejects one malformed record, and sorts accepted records chronologically. This is a local model, not a deployed lab ingestion test.

**Validation:** 4 automated self-tests passed locally using Python 3.12 with synthetic fixtures. The demo also ran successfully.

**Scope:** AI-assisted educational implementation. Review before operational use; the broader portfolio roadmap remains in progress.
