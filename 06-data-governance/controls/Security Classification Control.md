---
id: DA-CTL-0008
type: control
title: Security Classification Control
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
summary: Every governed data set carries a security classification that drives access, storage and sharing controls.
governs:
- '[[Metadata]]'
constrained-by:
- '[[GDPR]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Security Classification Control

## Control

Every governed data set carries a security classification that drives access, storage and sharing controls.

## Purpose

Protect data proportional to its sensitivity.

## Scope

Governed data sets and data elements.

## Owner

[[Security Architect]] (scheme); [[Data Owner]] (classification).

## Trigger

Registration of a data set; design review.

## Evidence

Classification metadata in catalog; access policy mapping.

## Validation

Catalog completeness check; design review.

## Exception Process

Temporary default to the most restrictive class.

## Consequences

Blocking for production use.
