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
publication_tier: open
owner: unassigned
reviewer: unassigned
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_date: 2027-03-29
sources: []
summary: Track governance lifecycle (`status`) and knowledge quality (`quality`) as two separate fields, reconcile the spec's Draft/Proposed ambiguity with two initial states, and treat the spec's `approval_status` as derived from `status`.
decision_status: proposed
governs:
- '[[Governance Lifecycle]]'
- '[[Knowledge Quality Model]]'
---

# Separate Lifecycle Status from Knowledge Quality

## Context

The spec defines a governance lifecycle (§13: Proposed … Retired), a quality status (§17: Draft … Superseded), and an `approval_status` field (§16). The §13 transition example starts at "Draft → Review" while the lifecycle list starts at "Proposed".

## Problem

How to represent these without redundant, contradictory fields?

## Options

1. One combined status field.
2. Two fields: `status` (governance lifecycle) and `quality` (content trust); `approval_status` derived.
3. Three fields as listed in the spec.

## Evaluation Criteria

Non-redundancy, expressiveness, validator enforceability, fidelity to spec.

## Trade-offs

- Option 1 loses information (a published object can still be of limited quality).
- Option 3 creates contradictions (`status: draft` with `approval_status: approved`).

## Decision

Proposed: option 2.
- `status`: `draft → proposed → under-review → validated → approved → published → (implemented) → deprecated → retired`, plus `rejected`. Both `draft` and `proposed` are initial states; the LLM may set at most `proposed`.
- `quality`: `draft | reviewed | validated | authoritative | deprecated | superseded`, with constraints on the compatible `status`.
- `approval_status` is **not stored**; it is derived (`approved: true` for approved/published/implemented/deprecated in `00-system/governance/lifecycle.yaml`).

**Flagged deviation from spec §16** (which lists `approval_status` as a field) — requires human approval.

## Consequences

- Validator enforces status–quality compatibility and allowed transitions (with `--base`).

## Assumptions

- Reviewers accept the derived approval status.

## Constraints

- Git history is the audit log of transitions.

## Related Architecture

- [[Governance Lifecycle]]
- [[Knowledge Quality Model]]
