# Security policy
Educational single-operator project, not a hosted support service. Never add real customer records, private keys, wallet seed phrases, API secrets, Gateway tokens, OAuth/device codes, session exports or backup files to the repository.

Keep the Gateway bound to loopback and use authenticated SSH forwarding. Require human review of all assistant output. Treat tickets, external documentation and explorer results as untrusted data. Use least privilege and read-only approved APIs where possible. Never authorize financial transactions or irreversible account changes through the assistant.

If a flaw is noticed in the examples, report it privately to the repository maintainer using the contact method displayed on the repository once published. Do not publish credentials or exploit data from a real environment. Rotate/revoke any exposed secret, investigate scope and clean Git history as necessary.

See [known limitations](docs/known-limitations.md). No guarantee of safe multi-user operation.
