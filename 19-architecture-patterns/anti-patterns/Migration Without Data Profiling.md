---
id: DA-APT-0005
type: anti-pattern
title: Migration Without Data Profiling
domain: Data Migration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
publication_tier: community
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
summary: Migration mappings are designed from documentation and schema only, without profiling the actual source data.
causes:
- '[[Overloaded Attribute]]'
mitigated-by:
- '[[Data Quality Gate]]'
- '[[Phased Data Migration]]'
---

# Migration Without Data Profiling

## Problem

Mappings assume documented behaviour; actual data contains undocumented codes, overloaded fields and invalid combinations.

## Symptoms

- Load failures late in the project; manual fix lists; reconciliation that never balances.

## Root Causes

- Schedule pressure; source access restrictions; overconfidence in documentation.

## Consequences

- Delays, data loss, corrupted history in the target.

## Detection

- No profiling results linked to mapping specifications.

## Remediation

- Profile early (value distributions, nulls, patterns, referential integrity); revise mappings; add [[Data Quality Gate|quality gates]] to rehearsals.

## Alternative Patterns

[[Phased Data Migration]] (learning between waves), [[Big Bang Data Migration]] with repeated rehearsals.

## When It May Be Acceptable

Tiny, fully understood data sets.
