# Local lab operations runbook

The original v0.2 project package uses Python 3.10+ and a local HTTP interface. Source files are not yet included in this documentation-only repository snapshot.

When operating the original project, start with `python3 desk.py` and open `http://127.0.0.1:8080`. Use fictional incidents and keep temporary credentials private. Stop the service with Ctrl+C. If the port is busy, use `python3 desk.py --port 8081`.

Check local health and metrics as authorized. If AI fails, verify Ollama is running and the configured model is installed; rule-based fallback should remain available. If storage fails, check permissions, disk space and concurrent writes. Stop the service before backing up the SQLite database; test restoration separately. Do not publish databases or logs containing sensitive data.

For every ticket: identify the problem, gather evidence, establish a theory, test it, implement a safe fix, verify service restoration and document the outcome or escalation.
