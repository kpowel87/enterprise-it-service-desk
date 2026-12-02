# Jira Service Management integration

The prototype uses explicit technician-initiated export to a personal Jira sandbox. Configure the site URL, service desk ID, request type ID and authorized API credentials in the local environment. Never commit credentials. Consult [Atlassian request API documentation](https://developer.atlassian.com/cloud/jira/service-desk/rest/api-group-request/).

## Validation
1. Start the local service with the required configuration.
2. Create a fictional incident and confirm its local ticket ID.
3. Export as technician. Verify the issue in Jira and compare its summary and description with the local record.
4. Record the Jira issue key and the local export state.
5. If export returns an uncertain or pending state, reconcile with Jira before retrying. Never reset the state blindly.

## Monitoring
The prototype includes local health and metrics interfaces. Prometheus and Grafana are optional integrations; a live external dashboard is not established by the available evidence.

See [incident investigation](../cases/001-jira-export.md) for the observed integration issue.
