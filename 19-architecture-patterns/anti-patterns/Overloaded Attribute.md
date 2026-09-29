---
id: DA-APT-0002
type: anti-pattern
title: Overloaded Attribute
domain: Data Modeling
layer:
- information
- logical
- physical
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
summary: One attribute carries different meanings depending on context, record type or time, instead of separate, well-defined attributes.
violates:
- '[[Meaning Before Representation]]'
---

# Overloaded Attribute

## Problem

A field such as `date_1` holds the start date for policies and the birth date for persons; `code` means different code lists per record type.

## Symptoms

- Interpretation depends on another column's value.
- Many CASE expressions in consumers.
- Quality rules that differ per record type for the same field.

## Root Causes

- Avoiding schema changes; generic "flexible" designs; reuse of legacy fields.

## Consequences

- Ambiguous reports; failed validations; migration mapping errors.

## Detection

- Profiling: value distributions differing strongly by record type; comments like "if type = X then …".

## Remediation

- Split into distinct attributes linked to distinct concepts; during migration, map per context.

## Alternative Patterns

[[Concept-to-Model Traceability]].

## When It May Be Acceptable

Generic key-value stores where the key explicitly identifies the meaning (then it is metadata-driven, not overloaded).
