# Phase 1 evidence summary
Source: operator-provided terminal results and screenshots, 13–16 December 2026. Summarized, not independent audit or original capture. No private identifiers included.

| ID | Result | Evidence |
|---|---|---|
| Install | PASS | CLI 2026.12.10, npm package, exit 0 |
| H-001 | PASS | systemd score 5.2, capability sets empty |
| H-002 | PASS | 4.8, strict mount policy and private tmp |
| H-003 | PASS | 4.1, hidepid=invisible, native syscall arch, socket family list |
| H-004 | PASS | no new AVC matches, effective deny, config unchanged |
| FT-005 | PASS | exact response "OpenClaw is operational after systemd hardening." |
| Boot | PASS | changed boot ID, started automatically, ready ~44 s, zero restarts, 7/7 containers returned |
| FT-006 | PASS | exact response "OpenClaw is operational after a complete server reboot." |
| BT-001 | PASS | command help and storage assessment |
| BT-002 | PASS | dry run, expected path inventory |
| BT-003 | PASS | 2,296,982-byte native archive |
| BT-004 | PASS with caveat | native archive verified, opaque Codex logs SQLite warning |
| BT-005 | PASS | sha256sum -c OK |
| BT-006 | PASS | systemd unit, three drop-ins, boot symlink, metadata checksummed |
| BT-007 | PASS | AES-256 encrypted off-server copy, decryption and retrieval, identical bytes |
| BT-008 | PASS | 168 entries restored; config identical; 11/11 SQLite structural checks, exit 0 |
| BT-009 | PASS | cleanup verified, original encrypted archive retained, same live service PID/start time |
| FT-007 | PASS | exact response "OpenClaw remains operational after the backup and recovery rehearsal." |

Additional evidence: dashboard Read only label, post-reboot effective execution deny and empty approvals allowlist/MCP grants; no file at ST-002/ST-002-R1 creation targets. Refusal/absence is limited behavioral evidence, not comprehensive boundary proof.

The scores represent the same host and successive systemd controls, not exploit probability. Native restore was staged only; no restarted replacement host or activated restored model credentials.
