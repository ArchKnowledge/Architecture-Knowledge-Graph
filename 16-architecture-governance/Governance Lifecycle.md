---
id: DA-GOV-0004
type: governance
title: Governance Lifecycle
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
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/298", note: "Prepared by an AI assistant. Verdict: good, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The lifecycle states of governed artifacts and knowledge objects, the allowed and invalid transitions, and who may perform each transition.
part-of:
- '[[Architecture Governance Model]]'
decided-by:
- '[[Separate Lifecycle Status from Knowledge Quality]]'
---

# Governance Lifecycle

## Purpose

Define the states a governed artifact (knowledge object, definition, model, decision) moves through, and which transitions are allowed. Machine-readable in `00-system/governance/lifecycle.yaml`; enforced by `dakb.py validate --base <ref>`.

## Scope

All objects in this repository; reusable for data definitions and models.

## States

The usual route has five steps:

```text
draft ─▶ proposed ─▶ validated ─▶ approved ─▶ published
```

| State | Meaning | Who sets it |
|---|---|---|
| draft | being written | author |
| proposed | ready for others; **the furthest that AI may go** | author / AI |
| validated | a person has reviewed this version, and the checks pass | reviewer |
| approved | a second person with the right role has decided | approver ([[Decision Rights Model]]) |
| published | part of a release | publisher |

The other states are for special cases:

| State | Meaning | Who sets it |
|---|---|---|
| under-review | a reviewer is looking at it; optional | reviewer |
| rejected | not accepted; can be reworked | reviewer / approver |
| implemented | carried out in a real architecture; decisions only | owner, with evidence |
| deprecated | no longer recommended | approver |
| retired | withdrawn, kept so that old links still work | approver |

## Allowed Transitions

`draft→proposed`, `proposed→draft`, `proposed→validated`, `proposed→under-review`, `under-review→proposed`, `under-review→validated`, `under-review→draft`, `under-review→rejected`, `validated→approved`, `validated→under-review`, `validated→rejected`, `approved→published`, `approved→deprecated`, `published→implemented`, `published→under-review` (revision, requires explicit approval), `published→deprecated`, `implemented→deprecated`, `deprecated→retired`, `rejected→draft`.

## Invalid Transitions (examples)

| Transition | Why invalid |
|---|---|
| draft → approved | skips review and validation |
| proposed → published | generation is not approval |
| validated → published | validation is not approval |
| deprecated → published | reinstatement requires a new review |
| retired → anything | terminal; create a superseding object |
| any → implemented (non-decision) | only decisions are implemented |

## Validated Requires a Review

From `validated` on, `evidence` holds a review by a person of the version as it is now. A source that somebody checked is not enough. The validator refuses the status without it.

## Approval Requires a Governance Record

A transition into `approved`, `published`, `implemented`, `deprecated` or `retired` is valid only together with a governance record for the object's current version ([[Status Change Requires Governance Record]]). Editing the status field alone is rejected by validation.

## Change Statuses Are Not the Same

For changes, the [[Architecture Change Process]] distinguishes: change proposed ≠ technically valid ≠ architecturally valid ≠ governance approved ≠ implemented.
