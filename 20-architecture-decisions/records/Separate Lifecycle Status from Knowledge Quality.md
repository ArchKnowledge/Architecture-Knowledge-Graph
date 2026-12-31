---
id: DA-ADR-0004
type: decision
title: Separate Lifecycle Status from Knowledge Quality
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
version: 0.1.2
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.2, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Track governance lifecycle (`status`) and knowledge quality (`quality`) as two separate fields, start at `draft` or `proposed`, and derive the approval status from `status`.
decision_status: proposed
---

# Separate Lifecycle Status from Knowledge Quality

## Context

The first design had three fields: a governance lifecycle (Proposed … Retired), a quality status (Draft … Superseded) and an `approval_status`. It was not clear whether the lifecycle starts at "Draft" or at "Proposed".

## Problem

How to represent these without redundant, contradictory fields?

## Options

1. One combined status field.
2. Two fields: `status` (governance lifecycle) and `quality` (content trust); `approval_status` derived.
3. Three fields, as in the first design.

## Evaluation Criteria

Non-redundancy, expressiveness, validator enforceability, closeness to the first design.

## Trade-offs

- Option 1 loses information (a published object can still be of limited quality).
- Option 3 creates contradictions (`status: draft` with `approval_status: approved`).

## Decision

Proposed: option 2.
- `status`: `draft → proposed → under-review → validated → approved → published → (implemented) → deprecated → retired`, plus `rejected`. Both `draft` and `proposed` are initial states; the LLM may set at most `proposed`.
- `quality`: `draft | reviewed | validated | authoritative | deprecated | superseded`, with constraints on the compatible `status`.
- `approval_status` is **not stored**; it is derived (`approved: true` for approved/published/implemented/deprecated in `00-system/governance/lifecycle.yaml`).

**Flagged deviation from the first design** (which lists `approval_status` as a field) — requires human approval.

## Consequences

- Validator enforces status–quality compatibility and allowed transitions (with `--base`).

## Assumptions

- Reviewers accept the derived approval status.

## Constraints

- Git history is the audit log of transitions.

## Related Architecture

- [[Governance Lifecycle]]
- [[Knowledge Quality Model]]
