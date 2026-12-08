---
name: performance-audit
description: Audit application performance, reliability, scalability, resource usage, concurrency, and operational limits without changing production code. Use during performance investigations, incidents, or release readiness checks.
---

# Performance and Reliability Audit Skill

Use before production release or when latency, throughput, memory, database load,
timeouts, or intermittent failures are reported.

## Review areas

- Slow or repeated database queries
- Missing or incorrect indexes
- N plus one access patterns
- Unbounded pagination, loops, retries, polling, or queues
- Connection, file, lock, and subscription lifecycle
- Timeout and cancellation behavior
- Concurrency and contention
- Cache correctness and invalidation
- Memory growth and large payloads
- Rate limits and backpressure
- Logging and metrics sufficient to diagnose incidents
- Graceful degradation and rollback

## Output

Report evidence, affected path, likely impact, severity, and a concrete
remediation sequence. Distinguish measured results from hypotheses. Do not
recommend premature complexity without a demonstrated bottleneck.
