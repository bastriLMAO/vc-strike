# Security Policy

## Reporting a security issue in VC-Strike

If you find a vulnerability in VC-Strike itself—such as command injection, unsafe path handling, deserialization, credential exposure, or a supply-chain issue—report it privately:

1. Use **GitHub Security Advisories → Report a vulnerability** for this repository, or
2. Contact the repository owner privately.

Do not publish exploitable details in a public issue. Maintainers should acknowledge a confirmed report within 72 hours where practical.

## Published-vulnerability assessment code

VC-Strike is an authorized security-assessment tool containing validation logic for publicly disclosed CVE-2026-59309 and CVE-2026-59310. The presence of that assessment code is expected and is not, by itself, a vulnerability in this repository.

## Responsible-use requirements

- Use the tool only against targets covered by written authorization.
- Define permitted hosts, ports, actions, evidence collection, and cleanup in the rules of engagement.
- Run `python -m vcstrike selftest` before an assessment.
- Prefer minimum-impact validation.
- Preserve evidence before cleanup.
- Remove all assessment artifacts and restore changed accounts.
- Protect logs, reports, exported VMs, and credential files as sensitive data.
- Follow applicable criminal, civil, privacy, and contractual requirements.
