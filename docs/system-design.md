# System design

The AI-assisted v0.2 prototype models a fictional remote workforce. A local Python HTTP service receives synthetic tickets, applies deterministic categorization and indicative priority, retrieves example knowledge articles, and optionally requests a local Ollama summary. A technician reviews the output before resolving or escalating. SQLite persists records; Jira export is an explicit one-way action.

```mermaid
flowchart LR
 A[Employee] --> B[Local ticket intake]
 B --> C[Rules and knowledge retrieval]
 C --> D[Optional Ollama summary]
 C --> E[Technician review]
 D --> E
 E --> F[(SQLite)]
 E --> G[Jira sandbox export]
 F --> H[Health and metrics]
```

## Design tradeoffs
- Rules remain authoritative; model output is advisory and never executes commands.
- Local role-separated Basic authentication is a lab control, not enterprise-grade SSO or TLS.
- Unique request keys and explicit export state reduce duplicate records; uncertain exports require reconciliation.
- SQLite is suitable for a small lab, but sustained concurrent writes require further evaluation.
- Regex redaction is best effort. Use only fictional data.

Production evolution would require secure authentication, TLS, auditing, rate limiting, access controls, a durable queue, stronger storage and independent evaluation. These are proposed improvements, not implemented claims.
