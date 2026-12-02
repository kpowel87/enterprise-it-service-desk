# Build-environment validation — December 2, 2026

AI-assisted scaffold was executed in the assistant's Python build environment, not the portfolio owner's Mac.

```text
test_agent_loss_not_recovery ... ok
test_all_faults ... ok
test_correlation ... ok
test_detection_and_recovery ... ok
test_healthy ... ok
test_no_duplicate ... ok
test_transient ... ok
Ran 7 tests
OK
```

Command-line demo: DNS fault starts at tick 1, opens a grouped incident at tick 2 (DNS and application checks), clears at tick 3, and a one-sample CPU spike at tick 4 is suppressed. One logical interval from onset to detection in this example; this is not an average or a wall-clock measurement.

HTTP smoke test: after starting a fixed DNS-failure scenario and waiting for the server to listen, /metrics returned lab_dns 0, lab_app 0, lab_network 1, and initially lab_active_incidents 0. After another observation approximately five seconds later, /incidents returned one open dns_failure incident with both symptoms.

An initial HTTP attempt happened before the server was ready; retrying with a startup readiness check succeeded. External Prometheus, Alertmanager, Grafana, live host telemetry, and Jira export were not tested. Independent reproduction and additional workload measurements remain pending.
