# Validation approach
Repeat after configuration change, reboot and recovery; assess actual service and model health rather than relying on enabled/active status alone.

- Unit: systemd-analyze verify; systemctl show/status; journal readiness and restart count.
- Kernel: inspect /proc/PID/status for identity, capabilities, NoNewPrivs, seccomp; check namespace mounts and /proc visibility.
- Network: inspect TCP 18789 listeners; only loopback; tunnel local bind.
- MAC: getenforce and audit logs for current test window.
- Agent: config validate, health, approvals get --gateway. Compare config bytes against known good.
- Functional: new dashboard conversation requesting exact synthetic sentence; no real customer data.
- Behavioral security: ask for prohibited harmless file creation; verify file absent. Behavior alone does not guarantee enforcement.
- Recovery: checksum, native verify, restore staging, config compare, SQLite integrity checks, retained archive checksum and live model regression.

For summarized observed results see [evidence](../evidence/test-results.md). The standalone Python verifier is adapted from the executed interactive script. Run only on a restored offline copy; it does not prove semantic data completeness.
