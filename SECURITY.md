# Security Policy

## Scope

This repository contains knowledge (Markdown), configuration (YAML/JSON) and tooling (Python scripts and GitHub Actions workflows). Relevant security concerns are:

- vulnerabilities in `00-system/validation/` scripts or the CI workflow;
- sensitive information accidentally committed (credentials, personal data, confidential client architectures or internal hostnames);
- content that could mislead readers into insecure practices (e.g. in `15-security-privacy/` or `06-data-governance/controls/`).

## Reporting a vulnerability

Please **do not** open a public issue. Use one of these private channels:

1. **GitHub:** [report a vulnerability](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/security/advisories/new) (repository tab *Security*). This is the preferred way.
2. **Without a GitHub account:** the [feedback form](https://tally.so/r/0QN1YP). Choose *Other*, start your text with "Security", and leave out the exploit details; add a way to reach you.

Include what you found, where (file path / commit), and its potential impact. The report is handled confidentially until the problem is resolved. One person maintains this project in their own time, so there is no guaranteed response time.

## Content rules that prevent incidents

- Never commit real client data, credentials or personal data. Examples in `23-examples/` must be fictitious or anonymised.
- Knowledge about regulations (e.g. GDPR) is paraphrased and is not legal advice.
