# Optional external monitoring (not live-validated)

These examples target native local processes on the same machine. Docker networking is not covered. Install the official tools independently and use only localhost bindings.

1. Run the Python server with a synthetic scenario on port 8090.
2. From this monitoring directory, validate the configuration with promtool check config prometheus.yml and promtool check rules alerts.yml when Prometheus tools are installed.
3. Start Alertmanager with alertmanager --config.file=alertmanager.yml --web.listen-address=127.0.0.1:9093.
4. Start Prometheus with prometheus --config.file=prometheus.yml --web.listen-address=127.0.0.1:9090.
5. In Prometheus check up{job="synthetic_it_lab"}, then lab_active_incidents and the Alerts page. Check Alertmanager's UI at localhost:9093. No email or external notification receiver is configured.
6. In a local Grafana instance, configure a Prometheus data source at http://127.0.0.1:9090. Create panels using lab_cpu, lab_ram, lab_disk, lab_dns, lab_network, lab_app, lab_agent, lab_errors, and lab_active_incidents. Set percentage units for CPU/RAM/disk and use state or count panels for the others.
7. Record screenshots only after successful verification, and redact sensitive information.

References: https://prometheus.io/docs/ ; https://grafana.com/docs/grafana/ . Configuration is an unverified example. The current Python server exports synthetic gauges; it is not a real monitoring agent.
