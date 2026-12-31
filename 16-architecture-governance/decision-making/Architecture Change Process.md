---
id: DA-GOV-0005
type: governance
title: Architecture Change Process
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
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: The governed process for architecture changes from change request through impact analysis, validation, governance decision, approval, artifact generation, implementation, verification and closure, with distinct change statuses.
part-of:
- '[[Architecture Governance Model]]'
realizes:
- '[[Governance Is Embedded in Delivery]]'
depends-on:
- '[[Data Lineage]]'
- '[[Decision Rights Model]]'
validated-by:
- '[[Architecture Review Control]]'
- '[[Decision Approval Control]]'
---

# Architecture Change Process

## Purpose

Govern changes to architecture (models, definitions, standards, decisions, knowledge objects) so that each change is analysed, validated at the right layer, decided by the right role, and verifiably implemented.

## Scope

Any change to governed architecture artifacts. For this repository, the process is implemented with Git branches and pull requests ([[Knowledge Repository Governance]]).

## Steps

| # | Step | Output | Role | Git realization (this repo) |
|---|---|---|---|---|
| 1 | Change Request | request with rationale, affected objects, layer | requester | issue / branch |
| 2 | Impact Analysis | affected objects via relationships and [[Data Lineage]] | [[Data Architect]] | graph export, backlinks |
| 3 | Architecture Validation | technical and architectural validity | reviewer | CI validation + review |
| 4 | Governance Decision | decision per [[Decision Rights Model]] | approver | a decision per level, written in the governance record |
| 5 | Approval | recorded approval, conditions | approver | the governance record, in the same pull request as the new status; changing the status alone approves nothing |
| 6 | Artifact Generation | regenerated models, docs, indexes, exports | maintainer / automation | `dakb.py index`, `export` |
| 7 | Implementation | change realized | delivery team | merge |
| 8 | Verification | evidence that implementation matches decision | reviewer | post-merge validation |
| 9 | Closure | change closed, lifecycle updated | owner | release tag |

## Distinct Change Statuses

| Status | Meaning | Established by |
|---|---|---|
| change proposed | request exists | step 1 |
| change technically valid | passes automated/formal checks (schema, naming, links) | step 3, automated |
| change architecturally valid | consistent with principles, layers, patterns | step 3, review |
| change governance approved | approved by role with decision rights | steps 4–5 |
| change implemented | realized and verified | steps 7–8 |

A change can be technically valid but architecturally invalid (e.g. a well-formed model violating [[Decisions Belong to Their Layer]]); or approved but not yet implemented. Reporting must not conflate these.

## Anti-pattern Avoided

[[Governance as Afterthought]].
