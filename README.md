# Enterprise IT Operations & Intelligence Portfolio

A personal IT support lab exploring incident management, technical troubleshooting, proactive infrastructure monitoring, and AI-assisted workflows for a fictional remote workforce.

**Status:** Active learning portfolio · Synthetic data only · No production deployment

## Projects

| Project | Focus | Current status |
|---|---|---|
| [01 — AI-Assisted Enterprise IT Service Desk](#project-01--ai-assisted-enterprise-it-service-desk) | Reactive support, incident triage, Jira integration | Documentation published; local Jira export partially validated |
| [02 — Proactive IT Infrastructure Monitoring & Intelligent Incident Detection](projects/infrastructure-monitoring/README.md) | Proactive monitoring, fault correlation, alert lifecycle | Runnable AI-assisted v0.1 scaffold; build-environment tests passed; personal validation pending |

## Project 01 — AI-Assisted Enterprise IT Service Desk

An AI-assisted Python prototype uses SQLite for ticket storage, deterministic classification, optional Ollama summaries, technician review and explicit export to a Jira Service Management sandbox. This repository contains the curated documentation snapshot; runnable Project 01 source and raw benchmark files are not yet published.

| Area | Evidence |
|---|---|
| System architecture | [System design](docs/system-design.md) |
| API and HTTPS troubleshooting | [Jira export case study](cases/001-jira-export.md) |
| Service desk integration | [Jira integration guide](docs/integrations.md) |
| Operational support | [Runbook](docs/runbook.md) |
| Testing and analysis | [Evaluation methodology](docs/evaluation.md) |
| Project management | [Milestones](docs/milestones.md) |
| Incident documentation | [Reusable incident report](templates/incident-report.md) |

A Python HTTPS certificate validation error was encountered during Jira integration testing. After troubleshooting, a new ticket appeared to export successfully, while a previous ticket still failed. The case study records known evidence and follow-up tests without claiming full resolution.

## Project 02 — Infrastructure monitoring

The [monitoring lab](projects/infrastructure-monitoring/README.md) includes runnable Python source, seven passing unit tests in the build environment, synthetic failure scenarios, incident correlation, a local metrics endpoint, and optional Prometheus/Alertmanager/Grafana setup examples. The [test evidence](projects/infrastructure-monitoring/evidence/test-results.md) and [operator runbook](projects/infrastructure-monitoring/runbook.md) describe reproducible verification and limitations. Connecting its incidents to Project 01 is a future milestone, not a completed integration.

## Scope and transparency

Both original scaffolds and documentation were AI-assisted. Build-environment tests and operator observations are distinct from independently reproduced results. The portfolio tracks actual personal practice and proposed next steps rather than claiming unsupported production deployments, measured business savings or completed integrations.

Credentials, ticket databases, raw logs and private information are excluded.
