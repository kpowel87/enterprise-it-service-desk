# Case 001 — Jira export and certificate validation

**Status:** Partial recovery; legacy ticket export remains unresolved (December 2, 2026).

## Incident
A Python-based local service desk was being connected to a Jira sandbox. During testing a Python HTTPS request failed with:

```text
URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate
```

A separate HTTP test returned status 200, suggesting the tested endpoint was reachable through that client. It did not establish that the ticket creation request succeeded.

## Diagnosis and observations
The Python exception indicates a certificate trust-chain validation problem. Compare the Python runtime and CA trust configuration with the successful HTTP client. Do not disable TLS verification. After troubleshooting, a newly created ticket appeared to export successfully according to the lab operator; exporting an older ticket still failed. The new Jira issue key and the final legacy-ticket error were not recorded in the available evidence.

## Next diagnostic steps
1. Verify the newer issue exists in Jira and record its issue key.
2. Compare the older and newer local export states, ticket payloads and request keys.
3. Inspect sanitized application errors and HTTP response status; distinguish certificate failure, request validation, authorization and duplicate-prevention state.
4. Reconcile uncertain exports against Jira before retrying.
5. Retest and document the exact fix and final outcome.

## Skills practiced
HTTPS/API troubleshooting, separating connectivity from application success, certificate validation, incident documentation, and regression testing.

No credentials, cookies, real user records or raw authentication headers are included.
