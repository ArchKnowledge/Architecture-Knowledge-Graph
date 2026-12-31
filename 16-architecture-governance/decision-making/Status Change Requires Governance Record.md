---
id: DA-GRL-0001
type: governance-rule
title: Status Change Requires Governance Record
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
version: 0.1.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: An object may only be approved, published, implemented, deprecated or retired when an append-only governance record establishes that transition for its current version.
rule_ref: AR-001
applies-to:
- '[[Governance Lifecycle]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Status Change Requires Governance Record

## Rule

Changing `status` approves nothing. The validator (E092) rejects any object in an approved state without a governance record for its current version in `00-system/governance/records/`; the governance-check workflow (G04) requires the record to be added in the same pull request.

## Rationale

A contributor must not be able to make knowledge authoritative by editing one field. Approval is a recorded decision by people with decision rights.

## Scope

All knowledge objects.

## Enforcement

Automated: E092, E098 (records are append-only), G04. Machine definition: `approval-rules.yaml` AR-001.

## Exceptions

None.
