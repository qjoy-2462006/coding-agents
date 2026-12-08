---
name: security-review
description: Review application changes for authentication, authorization, secrets, personal data, input validation, injection, abuse controls, dependency risk, and unsafe operational behavior. Use before merge or release and for security-sensitive changes; report findings without changing production code.
---

# Security Review Skill

Use before merge or release, and whenever a change touches auth, permissions,
personal data, payments, files, external services, or destructive actions.

## Review areas

- Authentication, session handling, token storage, expiry, and recovery
- Backend authorization and tenant/resource isolation
- Input validation and output encoding
- SQL, shell, template, path, and request injection
- Secrets, logs, error messages, and configuration
- Personal data storage, access, retention, export, and deletion
- File upload/download and signed URL boundaries
- Rate limits, lockout, replay, CSRF, and abuse controls
- Dependency and supply-chain risk
- Audit events for security and financial mutations
- Safe defaults, timeouts, retries, and failure behavior

## Output

Report Critical, High, Medium, and Low findings with file/line references,
impact, concrete remediation, and verification status. State what was checked
and what could not be verified. Do not hide uncertainty and do not modify
production code during a review.
