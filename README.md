# OpenClaw — AI Support Assistant

An independent educational project by **Veljko Stanojevic**, combining 11+ years of remote customer support and fraud detection experience with Linux administration, technical troubleshooting and AI-assisted support operations. Cisco CCST IT Support certified. Inspired by a Relay support role; not an official Relay integration or product.

**Status: Phase 1 (secure infrastructure and recovery) completed 16 December 2026.** Support-ticket automation and blockchain workflows are future phases, not demonstrated features.
**Version:** [Phase 1 milestone — v0.1.0](https://github.com/veljko-s/openclaw-ai-support-assistant/tree/v0.1.0)

## What is demonstrated
- Installed OpenClaw on a dedicated physical RHEL host under an unprivileged account, using a user-local npm prefix.
- Configured a cloud model, token-protected loopback Gateway and SSH/Tailscale access.
- Diagnosed a model-harness execution conflict and SELinux systemd startup denial without disabling security controls.
- Progressively hardened a reproducible systemd service; systemd exposure score decreased 8.7 → 5.2 → 4.8 → 4.1 (lower means more configured systemd restrictions, not measured exploit risk).
- Verified automatic startup after full reboot and retained operation of seven existing containers.
- Created, encrypted, transferred and recovered a native backup from another machine. All 11 restored SQLite databases passed structural integrity checks. Live Gateway was not restarted during rehearsal.

## Architecture

```mermaid
flowchart LR
  B[Ubuntu browser] -->|localhost| S[SSH client]
  S -->|SSH over Tailscale| G["RHEL Gateway · loopback"]
  G --> A["Unprivileged support agent"]
  A -->|Cloud inference| M[OpenAI model]
  G --> D["Private config and SQLite"]
  D --> E["Encrypted backup on second machine"]
```

## Read the project
- [Architecture and trust boundaries](docs/architecture.md)
- [Installation overview](docs/installation.md)
- [Security hardening](docs/security-hardening.md)
- [Troubleshooting case studies](docs/troubleshooting.md)
- [Backup and recovery](docs/backup-and-recovery.md)
- [Testing and validation](docs/testing-and-validation.md)
- [Known limitations](docs/known-limitations.md)
- [Roadmap](docs/roadmap.md)
- [Acceptance evidence summary](evidence/test-results.md)
- [Security policy](SECURITY.md)
- [Service example](config/systemd/openclaw-gateway.service)
- [SQLite staging verifier](scripts/verify-sqlite-integrity.py)

## Reproduce safely
Examples are version-specific and require review for your host. They contain no credentials, customer data, public endpoints or live backups. Do not deploy as root or give tools unrestricted execution. The verified environment used OpenClaw 2026.12.10, Node 24.24.0, RHEL 10.3 and systemd 257.

Evidence is summarized from the operator's terminal captures and UI tests; raw logs, screenshots and private archives are intentionally not included. No production readiness or security certification is claimed.
