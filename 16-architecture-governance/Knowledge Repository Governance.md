---
id: DA-GOV-0007
type: governance
title: Knowledge Repository Governance
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/298", note: "Prepared by an AI assistant. Verdict: good, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: How this knowledge base itself is governed — repository roles, Git workflow, automated validation, human-in-the-loop approval and rules for LLM contributions.
part-of:
- '[[Architecture Governance Model]]'
validated-by:
- '[[Mandatory Metadata Control]]'
- '[[Traceability Control]]'
---

# Knowledge Repository Governance

## Purpose

Govern the knowledge base as an architecture repository.

## Scope

All content in this repository, including `00-system/`.

## Repository Roles

Machine-readable in `00-system/governance/roles.yaml` (repository roles and governance roles, with members).

| Role | Accountable for | May |
|---|---|---|
| Knowledge Owner | content of an object | create, edit, request review |
| Domain Owner | coherence of a domain | approve domain objects, assign reviewers, resolve conflicts |
| Reviewer | content review | record a review in `evidence`, set validated / reviewed, reject |
| Approver | governance decision | set approved, authoritative, approve deprecation |
| Publisher | releases | set published, tag releases |
| Maintainer | `00-system`, tooling, CI | change schemas, vocabularies, validation |
| LLM assistant | nothing | discover, extract, propose, classify, link, validate — **never** approve, publish or overwrite authoritative knowledge |

Every important object carries `owner`, `reviewer`, `version`, `created`, `updated` and `status` (approval status is derived from `status`, see [[Separate Lifecycle Status from Knowledge Quality]]).

## Git Workflow

```text
Every change:  Branch → Change → Automated validation (CI) → Merge → Website
Later:         Review by a person → Approval with a governance record → Release (tag)
```

- A pull request merges when its required checks pass, and the website follows. Everything on it is `proposed` until it is approved, so being on the website does not mean approved. See [[Knowledge Change Review Process]] for the pull requests that wait for the owner.
- Two workflows run on every pull request: ci (jobs schema, knowledge, links, build) and governance-check. BLOCKING ERRORs fail the build; WARNINGs must be acknowledged in the PR description.
- Approval is established by an append-only governance record (`00-system/governance/records/`) with one decision per required governance level — see [[Status Change Requires Governance Record]] and [[Knowledge Change Review Process]].
- Status transitions are checked against the lifecycle; ID changes are rejected.
- Changes to objects with quality `authoritative` raise a warning that explicit approval must be recorded in the pull request.

## Human-in-the-Loop

```text
LLM: discover · extract · propose · classify · link · validate
                     ▼
Human architect: review · decide · approve
                     ▼
            Knowledge repository
```

Generation is not approval. LLM-created objects enter at status `proposed` with quality `draft`, owner `unassigned`, and `sources: []` unless a verified source exists.

## LLM Build Workflow

Look at what exists → find what is missing → write or change topics → link them → run the checks → open a pull request, which merges when the checks pass → a person reviews, and may approve later.
