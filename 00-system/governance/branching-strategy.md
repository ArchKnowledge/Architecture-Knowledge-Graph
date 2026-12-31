# Branching strategy

**`main`** is the validated knowledge base: every commit on `main` has passed the required checks, and every approved object on it has a governance record.

Changes happen on short-lived branches and reach `main` only through a pull request:

| Branch | Use | Example |
|---|---|---|
| `feature/<id>-<name>` | new or changed knowledge object | `feature/DA-PAT-0017-audit-trail` |
| `fix/<id>-<name>` | correction to an object | `fix/DA-CON-0010-typo` |
| `schema/<change>` | schemas, metadata schema, JSON Schemas | `schema/metadata-v2` |
| `taxonomy/<change>` | domains, types, layers, terminology, relationship vocabulary | `taxonomy/add-capability-type` |
| `governance/<change>` | roles, decision rights, approval rules, lifecycle, records | `governance/review-rules` |
| `release/<version>`, `website/…`, `docs/…`, `system/…` | releases, site, documentation, tooling | `release/v2026.1` |

The governance-check workflow warns on names that do not follow this table (G02).

## Required repository settings (owner action)

These cannot be set from files in the repository:

1. Create `main` and make it the default branch.
2. Protect `main`: require pull requests, require status checks `schema`, `knowledge`, `links`, `governance`, `build`, disallow force pushes. When a second code owner joins, also require one approval and review from Code Owners (approval-rules.yaml AR-008). On the current plan GitHub enforces this only while the repository is public (`CONTRIBUTING.md`, *Repository setup decisions*).
3. Assign people to roles in `roles.yaml` and extend `.github/CODEOWNERS` per domain.
