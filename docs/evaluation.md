# Evaluation methodology

The original AI-assisted project includes a synthetic regression benchmark, holdout scenarios, local HTTP load tests and an AI review worksheet. The build documentation reports successful non-live test commands; these are not independently reproduced operator results.

The initial benchmark generated 500 tickets from 35 templates across seven categories. Repeated wording limits generalization. Classification accuracy and rule latency are not equivalent to real-world resolution rates or AI quality. The v0.2 milestone documentation reports a 400-request loopback load test with 1–20 concurrent clients; this is not an enterprise capacity guarantee.

## Reproduction plan
- Record the exact source revision, OS, Python version and hardware.
- Run unit tests, regression benchmark, holdout test and load test from the original project package.
- Record sample counts, accuracy, error rates, p95 latency and limitations.
- For live AI, compare manual, rule-only and AI-assisted summaries using unseen synthetic cases. Score correctness, missing details, unsafe claims and review time.

Do not claim measured productivity gains or live AI quality until independently evaluated. Any business scenario must be labeled hypothetical.
