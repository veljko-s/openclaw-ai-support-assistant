# Architecture
Physical RHEL 10.3 host, 4 CPU threads, 15 GiB RAM, cgroup v2/systemd 257, Node 24.24.0, npm 11.21.3. Ubuntu laptop is the admin client. OpenClaw 2026.12.10 is installed under an isolated ordinary service account with a private home and user-local npm prefix; no sudo or Docker group.

The authenticated browser uses an SSH local forward over Tailscale to a token-protected Gateway bound to 127.0.0.1 and ::1. No Tailscale Serve/Funnel or external channels. The configured agent (support-assistant) uses OpenAI cloud inference through the embedded OpenClaw runtime. The external provider receives inference inputs; local gateway does not equal local inference. No semantic memory embeddings or autonomous scheduler enabled.

Threat model: one trusted operator; untrusted ticket content. Separate admin privilege, service UID, gateway token/device pairing, provider authorization, OS sandbox policies and tool restrictions. Systemd unit owned by root, application package/state owned by service account. The service can write its home; this is not strong separation between mutually untrusted agents or a dedicated MAC domain.
