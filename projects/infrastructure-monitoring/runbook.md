# Operator practice and incident response

1. Run the unit tests and record Python version, OS, date, pass/fail and source revision.
2. Start the healthy scenario and verify the metrics endpoint responds.
3. Stop it, start DNS failure, view metrics, and revisit incidents after the second observation. Explain why one grouped incident represents two symptoms.
4. Repeat CPU, memory, disk, application, network, agent and error-burst scenarios. Record expected and observed outcomes, including any discrepancies.
5. Run the command-line demo; identify incident detection and clearance ticks and explain why the CPU spike does not produce an incident.
6. Modify one threshold or add a novel synthetic scenario. Write a test, reproduce the behavior, and document what you changed and why.
7. Optionally run the external monitoring stack with the example configuration and record verified results separately.

## Measurement

Mean time to detect (MTTD) = average elapsed time from injected fault onset to detection. Mean time to resolve (MTTR) = average elapsed time from incident onset or detection (state the chosen definition) to verified recovery. Measure actual wall-clock time in controlled repeated runs; the demo's tick indexes are logical steps, not measured wall-clock durations.

Track false positives among healthy or transient cases, missed detections among injected faults, correct correlation, and resource overhead. Separate synthetic results from real-world claims. Do not claim downtime avoided or cost savings without measured baselines and explicit assumptions.

## Incident handling

Verify scope, collect evidence, identify likely causes, test the theory, document actions, restore and verify service, and escalate as needed. A monitoring alert is an indication, not proof of a root cause. Do not automatically restart services, clear logs, or alter credentials.

## Future work

Real synthetic probe schedules, persistent incident store, independent service desk ticket adapter with idempotency and reconciliation, monitoring-stack validation, secure deployment, optional human-reviewed AI log summaries, and independently measured latency and reliability.
