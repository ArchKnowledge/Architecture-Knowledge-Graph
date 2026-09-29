---
id: DA-CTL-0001
type: control
title: Mandatory Metadata Control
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
summary: Every governed artifact carries the mandatory metadata defined by its schema before it may leave draft/proposed.
realizes:
- '[[Metadata Is Captured by Design]]'
part-of:
- '[[Architecture Governance Model]]'
---

# Mandatory Metadata Control

## Control

Every governed artifact carries the mandatory metadata defined by its schema before it may leave draft/proposed.

## Purpose

Guarantee findability, accountability and traceability.

## Scope

Knowledge objects; governed data sets and data elements.

## Owner

Maintainer (repository); [[Data Steward]] (data assets).

## Trigger

Every commit / pull request; catalog registration of a data asset.

## Evidence

Validator report (no E024/E025 errors); catalog completeness report.

## Validation

Automated: `dakb.py validate` rules E020–E032. For data assets: catalog completeness checks.

## Exception Process

Temporary exception approved by domain owner, recorded with expiry.

## Consequences

Blocking: object cannot be merged / asset cannot be published.
