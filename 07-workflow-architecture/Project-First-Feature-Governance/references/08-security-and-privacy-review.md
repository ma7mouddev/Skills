# Security and Privacy Review

## Threat-model first

Before flagging a vulnerability, trace the data flow and confirm:
- what asset is at risk;
- who can reach the code path;
- whether the input is attacker-controlled or server-controlled;
- which validation, sanitization, framework protections, and authorization checks already exist;
- how the code is configured and deployed;
- what impact a successful exploit would have.

Do not report a security flaw based only on a suspicious API or a pattern match. Follow source-to-sink flow and account for framework defaults. Report false-positive uncertainty honestly.

## Assets and boundaries

Inventory sensitive data, credentials, sessions, tokens, tenant data, payment/account operations, files, admin actions, audit records, and external integrations. Mark browser/server, public/private network, tenant, service, queue, and third-party boundaries.

## Review checklist

### Identity and authorization
- Authentication required on protected paths.
- Object-level and function-level authorization at the authoritative server boundary.
- Tenant scoping enforced server-side, not trusted from client claims.
- Least privilege for service accounts, jobs, and integrations.
- Session/token lifecycle, expiry, rotation, revocation, and secure cookie flags.

### Input and output
- Validation at trust boundaries using allowlisted schemas and length/range limits.
- SQL/NoSQL/command/template injection protections.
- Context-aware output encoding; dangerous HTML/DOM sinks reviewed.
- CSRF and CORS policy appropriate to authentication model.
- Path traversal, archive extraction, file upload type/size/content, and malware risks.
- SSRF, redirects, DNS/IP allowlists, and metadata endpoint protection.
- Safe deserialization and prototype/object injection risks.

### Data and cryptography
- Minimize collected/stored sensitive data.
- Encrypt in transit and at rest where required by the platform/threat model.
- Use vetted platform cryptography and password hashing; do not invent algorithms.
- Protect secrets in code, logs, traces, error messages, build artifacts, and client bundles.
- Define retention, deletion, export, consent, and audit needs.

### Business logic and abuse
- Rate limits and resource caps for expensive or sensitive actions.
- Price/quantity/ownership/state validated server-side.
- Duplicate requests and replay handled where relevant.
- Workflow transitions enforced, not trusted from UI sequence.
- Abuse cases, enumeration, automation, and privilege escalation considered.

### Supply chain and operations
- Dependency provenance, vulnerabilities, maintenance, and license constraints.
- CI/CD permissions, secret exposure, artifact integrity, and deployment identity.
- Security headers, TLS, CORS, network egress, debug mode, and default configs.
- Logs are useful but do not expose credentials or unnecessary personal data.

## Finding confidence and severity

For each finding include:
- severity: `CRITICAL`, `HIGH`, `MEDIUM`, `LOW`, or `INFO`;
- confidence: `HIGH`, `MEDIUM`, or `LOW`;
- affected file/symbol and reachability;
- attacker-controlled source and vulnerable sink;
- preconditions and realistic impact;
- existing mitigations considered;
- remediation and regression test.

Report confirmed exploitable patterns as findings. Put plausible but unconfirmed issues under `NEEDS VERIFICATION`. Do not promote theoretical best practices into confirmed vulnerabilities. Avoid absolute claims when the runtime environment or configuration is unavailable.

## Security approval boundary

Any change to authn/authz, tenant isolation, cryptography, secrets, payment flows, sensitive-data retention, destructive data handling, or public exposure must be elevated to `DEEP` analysis. If production risk or compliance ownership is involved, identify the human owner who must accept residual risk. Security sign-off is not implied by feature-plan approval.
