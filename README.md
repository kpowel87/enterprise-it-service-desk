# Enterprise IT Service Desk Portfolio

A personal IT support lab exploring incident triage, technical troubleshooting, ticket management, knowledge retrieval and AI-assisted workflows for a fictional remote workforce.

**Project status:** Active learning project · Documentation snapshot · Synthetic data only

## Project overview
An AI-assisted Python prototype uses SQLite for ticket storage, deterministic classification, optional Ollama summaries, technician review and explicit export to a Jira Service Management sandbox. The project explores the workflow of a Tier 1 support technician without using production or employer data.

## Portfolio highlights
| Area | Evidence |
|---|---|
| System architecture | [System design](docs/system-design.md) |
| API and HTTPS troubleshooting | [Jira export case study](cases/001-jira-export.md) |
| Service desk integration | [Jira integration guide](docs/integrations.md) |
| Operational support | [Runbook](docs/runbook.md) |
| Testing and analysis | [Evaluation methodology](docs/evaluation.md) |
| Project management | [Milestones](docs/milestones.md) |
| Incident documentation | [Reusable incident report](templates/incident-report.md) |

## Current findings
A Python HTTPS certificate validation error was encountered during Jira integration testing. After troubleshooting, a new ticket appeared to export successfully, while a previous ticket still failed. The case study records the known evidence and follow-up tests without claiming full resolution.

## Scope and transparency
The original scaffold and improvements were AI-assisted. This repository currently contains a curated documentation snapshot, not the runnable application source or raw benchmark files. Build-environment tests and personal observations must not be confused with independently reproduced results. No production deployment or verified business savings are claimed.

The lab is intended for safe practice with synthetic data. Credentials, ticket databases, raw logs and private information are excluded.
