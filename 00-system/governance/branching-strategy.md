# Branches

`main` holds everything that passed the checks, approved or not; the `status` of a topic says which. Nobody changes `main` directly. Each change has its own short-lived branch and a pull request.

| Begin the name with | For | Example |
|---|---|---|
| `feature/` | something new in the knowledge | `feature/audit-trail` |
| `fix/` | a correction | `fix/typo-ontology` |
| `review/` | recording a person's review | `review/data-stores` |
| `governance/` | roles, rules, lifecycle, approvals | `governance/approve-taxonomy` |
| `schema/`, `taxonomy/` | the rules for fields, types and terms | `schema/metadata-v2` |
| `docs/`, `website/`, `system/`, `release/` | manuals, website, programs, releases | `docs/readme` |

After it comes a short name in lower case. The check on a pull request gives a warning for another name (G02).
