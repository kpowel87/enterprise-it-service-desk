# Proactive IT Infrastructure Monitoring & Intelligent Incident Detection

**Status:** AI-assisted v0.1 scaffold; build-environment tests passed; independent operator practice and external integration validation pending.

## Purpose

This companion to the [IT service desk](../../README.md) explores proactive IT operations: detect and group synthetic infrastructure faults before an employee reports them. It is an educational local simulation, not a production monitoring platform or a real endpoint agent.

## Architecture

```mermaid
flowchart LR
  A[Synthetic telemetry] --> B[Python rule engine]
  B --> C[Grouped incident records]
  B --> D[Metrics endpoint]
  D -. optional scrape .-> E[Prometheus]
  E -. optional alerts .-> F[Alertmanager]
  E -. optional dashboard .-> G[Grafana]
  C -. future reviewed export .-> H[IT service desk / Jira]
```

Solid connections are implemented in the prototype. Dotted paths are integration plans or configuration examples, not live-verified components. No model inference, autonomous repair or external ticket creation is implemented.

## Run the lab on a Mac

Requires Python 3.9+ and no third-party Python packages. From the folder containing this README:

```sh
python3 -m unittest -v
python3 monitor.py
python3 monitor.py --serve --scenario dns
```

The first two commands run tests and a fixed incident timeline; the last serves a fixed synthetic DNS-failure scenario. Visit http://127.0.0.1:8090/metrics and http://127.0.0.1:8090/incidents in your browser. Revisit after at least five seconds for a second observation. Stop with Ctrl+C. Try cpu, memory, disk, network, app, agent, logs, or healthy as the scenario. Use --port if needed.

The HTTP server observes only when requested, at most once per five-second interval; it does not continuously collect telemetry. Incidents are held in memory. The command-line timeline demonstrates recovery; the HTTP scenario is fixed for each run.

## Detection logic

| Scenario | Expected incident |
|---|---|
| Healthy | None |
| CPU, RAM or disk at 90% or above | Corresponding high-utilization alert |
| DNS failure and app failure | One DNS incident with related symptoms |
| Network failure with DNS and app failure | One network incident with related symptoms |
| App failure and error burst | One application incident |
| Agent failure | Telemetry unavailable; existing alerts are not cleared on missing evidence |
| Log error burst | Error-burst incident |

Two observed samples with the condition present open an incident; a single brief spike does not. Repeated samples update an existing incident rather than open duplicates. A healthy observed sample clears the corresponding incident. These thresholds and correlations are demonstration hypotheses, not validated production root-cause analysis.

## Evidence and next steps

- [Build-environment test evidence](evidence/test-results.md)
- [Operator practice and measurement plan](runbook.md)
- [Optional monitoring stack setup](monitoring/README.md)

The seven unit tests and local HTTP smoke test were run by the assistant in a build environment on December 2, 2026. Reproduce them on your own machine, explain the code, inject a new case and document your own changes before claiming hands-on implementation on a resume. The first version is AI-assisted.

All telemetry is fictional. The HTTP service binds to loopback only and has no authentication. Never expose it publicly. Prometheus, Alertmanager and Grafana examples are not live-validated; never use production systems or credentials in this lab.
