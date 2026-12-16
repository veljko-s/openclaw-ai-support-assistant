# Security hardening
Application settings observed at phase end (only selected nonsecret values):
| Setting | Value |
|---|---|
| gateway.mode / bind / auth.mode | local / loopback / token |
| gateway.tailscale.mode | off |
| tools.profile | minimal |
| tools.exec.mode | deny |
| tools.fs.workspaceOnly | true |
| tools.elevated.enabled / browser.enabled | false |
| tools.deny | exec, process, gateway, browser, plugins, sessions_spawn, subagents |
| cron.enabled / memory-core dreaming | false |
| memory.search.enabled / rememberAcrossConversations | false |
| Model-specific agentRuntime.id | openclaw |

The filesystem option does not enable filesystem tools in minimal profile. Avoid broad alsoAllow expansion. Host effective execution policy verified deny; no allowlist/MCP grants. Device pairing for the human operator is separate from model tool access.

## Service hardening
Review [unit](../config/systemd/openclaw-gateway.service) and three drop-ins. Root-owned installation, service UID unprivileged. Verify incrementally and keep rollback copy.
| Control group | Score |
|---|---|
| baseline, NoNewPrivileges, ProtectHome, restrictive umask | 8.7 |
| H-001: empty capabilities, kernel/clock/realtime/SUID protection | 5.2 |
| H-002: strict filesystem, explicit writable service home, private tmp | 4.8 |
| H-003: invisible /proc, native syscall arch, hostname, allowed socket families | 4.1 |

Evidence after reboot: effective/bounding/ambient capabilities zero, NoNewPrivs=1, seccomp mode 2 / 24 filters, loopback listeners; SELinux enforcing and no new recorded AVC matches. AF_UNIX/AF_INET/AF_INET6/AF_NETLINK retained for compatibility; destination egress not restricted. Cgroup delegation preserved observed I/O isolation.

Check `systemd-analyze security`, unit effective properties, /proc process status, mount namespace, journal, listeners, actual model response. Scope of score: systemd only; no measured probability of compromise. Reference: https://www.freedesktop.org/software/systemd/man/257/systemd-analyze.html.
