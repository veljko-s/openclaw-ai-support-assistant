# Backup and recovery
Separate application archive from infrastructure (systemd configuration, version and SELinux mapping metadata). Use native SQLite-aware archive, not raw copies of active DB files. Both config and backups may hold secrets.

Verified flow:
1. Native dry run then `openclaw backup create --output <private-archive> --verify`.
2. Native verify, SHA-256 and permission checks (0600).
3. Infrastructure tar with three hardening drop-ins, startup symlink and metadata; checksums verified.
4. Stream bundle into GnuPG symmetric AES-256; no additional combined plaintext file. Keep passphrase separately.
5. Copy only encrypted archive and checksum over authenticated SSH to another machine.
6. Verify ciphertext checksum and decrypt/list there. Retrieved encrypted copy to separate destination on server, compared bytes, decrypted into private directory and verified internal checksums.
7. Native `backup restore <recovered-archive> --target <fresh-staging-dir>` under service account, outside live state. Restore is not activation. Compare configuration, test SQLite structure, clean temporary data.
8. Recheck original archives and live service/config/model.

Results: 2.2 MiB application archive; 168 entries restored, ~13 MiB restored state, 11/11 databases structurally healthy. Recovery did not restart live Gateway. The native backup explicitly archived one Codex log database and companions opaque; structural check does not guarantee a consistent captured transaction instant. No complete rebuilt-host restore or RTO/RPO measurement. Two-machine backup is not 3-2-1. Never publish archive, secret, or credential content.

References: https://docs.openclaw.ai/install/backups ; https://docs.openclaw.ai/cli/backup ; https://www.sqlite.org/pragma.html#pragma_integrity_check.
