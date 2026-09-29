---
id: DA-CTL-0003
type: control
title: Model Validation Control
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
summary: Data and semantic models pass formal validation (well-formedness, constraints, consistency) before approval.
validates:
- '[[Ontology]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Model Validation Control

## Control

Data and semantic models pass formal validation (well-formedness, constraints, consistency) before approval.

## Purpose

Detect formal defects before they propagate to implementation.

## Scope

Information, logical and physical models; ontologies.

## Owner

[[Information Architect]] / [[Data Architect]]; [[Ontology Engineer]] for ontologies.

## Trigger

Model version submitted for review.

## Evidence

Validation report attached to the review.

## Validation

Automated where tooling allows (schema checks, reasoner consistency); manual review otherwise.

## Exception Process

Known defects accepted with owner approval and remediation date.

## Consequences

Blocking for approval.
