# Installation overview
This is a reproducibility guide, not an unattended deployment script. On a fresh host, use supported RHEL repositories for prerequisites; verify Node/npm and Git/compiler tools. RHEL registration resolved the original dependency failure.

1. Create a dedicated ordinary account with home /opt/openclaw, 0700 permissions, locked password, no sudo or docker group. Check SSH access separately.
2. Apply persistent SELinux home equivalence only if not already configured, preview and apply restorecon; keep enforcing.
3. As service user, set umask 077, npm prefix to $HOME/.npm-global, and add its bin directory to PATH.
4. Download official installer over HTTPS; inspect source, compare revisions, check syntax and record a fingerprint. Use dry run. Historic install used latest and resolved v2026.12.10; pin an audited version for reproduction. Recorded hash was not independently authenticated.
5. Interactive onboarding: local Gateway, loopback, token authentication, no external channels or exposure, choose provider authorization privately, skip optional automations/plugins. No credentials in command history or repository.
6. Apply [security policy](security-hardening.md), validate and test foreground Gateway. Stop it before systemd setup.
7. Review included unit/drop-ins, install root-owned files, verify, daemon-reload, start, test each stage; enable for boot only once healthy.

Representative nonsecret commands:
```bash
npm config set prefix "$HOME/.npm-global"
curl -fsSL --proto '=https' --tlsv1.2 https://openclaw.ai/install.sh -o install-openclaw.sh
bash -n install-openclaw.sh
sha256sum install-openclaw.sh
bash install-openclaw.sh --install-method npm --runtime node --no-onboard --dry-run
```
Inspect installer and local help before execution; the dry run does not install. On the admin client, use a verified host address and account:
```bash
ssh -N -o ExitOnForwardFailure=yes -o ServerAliveInterval=30 -o ServerAliveCountMax=3 -L 127.0.0.1:18789:127.0.0.1:18789 ADMIN@SERVER
```
Replace placeholders; browser http://127.0.0.1:18789/ locally. Pair own device and enter token privately. See official https://docs.openclaw.ai/cli/onboard and https://docs.openclaw.ai/gateway/security.
