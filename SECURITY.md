# Security Policy

## Reporting a vulnerability
Do not open a public issue for an exploitable vulnerability. Contact the repository maintainer privately through the security contact configured in the GitHub repository settings.

## Security baseline
- Never commit API keys, tokens, passwords, certificates, or production data.
- Use `.env.example` for variable names and placeholders only.
- Treat retrieved documents, prompts, model responses, and tool outputs as untrusted input.
- Enforce authorization outside the model; never rely on prompt instructions as an access-control boundary.
- Use least-privilege credentials and read-only database access by default.
- Require explicit approval for consequential external actions.
- Isolate code execution and untrusted file parsing.
- Redact sensitive values from logs and traces.
- Pin dependencies and review security advisories.

## Scope
Security issues in code, configuration, deployment examples, and documentation are in scope. Do not test against systems you do not own or have explicit permission to assess.
