# Security Policy

## Scope

This repository contains knowledge (Markdown), configuration (YAML/JSON) and tooling (Python validation scripts and a GitHub Actions workflow). Relevant security concerns are:

- vulnerabilities in `00-system/validation/` scripts or the CI workflow;
- sensitive information accidentally committed (credentials, personal data, confidential client architectures or internal hostnames);
- content that could mislead readers into insecure practices (e.g. in `15-security-privacy/` or `06-data-governance/controls/`).

## Reporting a vulnerability

Please **do not** open a public issue. Use GitHub's private vulnerability reporting ("Report a vulnerability" under the repository's *Security* tab), or contact the repository owner privately via GitHub.

Include what you found, where (file path / commit), and its potential impact. You will receive an acknowledgement, and the issue will be handled confidentially until resolved.

## Content rules that prevent incidents

- Never commit real client data, credentials or personal data. Examples in `23-examples/` must be fictitious or anonymised.
- Knowledge about regulations (e.g. GDPR) is paraphrased and is not legal advice.
