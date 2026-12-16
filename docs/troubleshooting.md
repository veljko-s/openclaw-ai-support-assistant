# Troubleshooting case studies
| Incident | Diagnostic evidence | Action and verification |
|---|---|---|
| RHEL build dependencies unavailable | Initial install failed on unregistered host | Registered and enabled official repos; successful npm installation |
| OAuth flow cancellation slow | Existing device-flow parent and watch child | Waited for clean exit, archived partial private state and retried |
| Native Codex harness denied | Log explicitly rejected effective exec mode deny | Selected embedded OpenClaw runtime for configured model, retained deny and verified completion |
| Systemd 203/EXEC | journal permission denied; AVC init_t access to user_home_t CLI symlink | Started /usr/bin/node with explicit CLI script argument; SELinux remained enforcing, service ready |
| Deep audit scope incomplete | connected-no-operator-scope while direct RPC worked | Preserved auth and documented unresolved read scope |
| Embeddings quota exhaustion | HTTP 429 credit_balance_exhausted | Disabled memory search; completion still operational |
| Dashboard disconnected | Tunnel closed on admin client | Re-established SSH port forward without exposing Gateway |
| Checksum path error | Relative basename and wrong working directory | Verified from correct directory; removed empty failed checksum |
| Opaque Codex database warning | Native verify succeeded but log DB/WAL/SHM not snapshot checked | Staged restoration and independent structural checks; all 11 passed, consistency caveat retained |

Method: capture evidence, isolate likely cause, change one component, verify outcome and document remaining uncertainty. No broad sudo grants, auth bypass or SELinux disablement used to resolve failures.
