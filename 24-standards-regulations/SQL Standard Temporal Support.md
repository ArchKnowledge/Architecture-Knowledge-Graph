---
id: DA-STD-0010
type: standard
title: SQL Standard Temporal Support
domain: Standards & Regulations
status: proposed
quality: draft
confidence: medium
epistemic_status: external-standard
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
summary: Temporal features of the SQL standard (ISO/IEC 9075), introduced in SQL:2011 — application-time period tables and system-versioned tables.
aliases:
- SQL:2011 temporal
- ISO/IEC 9075 temporal
issuing_organization: ISO/IEC JTC 1
standard_version: ISO/IEC 9075:2011 and later editions
standard_date: '2011'
---

# SQL Standard Temporal Support

## Scope

Period definitions on tables; application-time period tables (valid time); system-versioned tables (transaction time); temporal predicates and query syntax such as `FOR SYSTEM_TIME AS OF`.

## Requirements

DBMS conformance varies per product and feature; check each product.

## Applicability

Physical realization of [[System-Versioned History Table]] and [[Bitemporal Data Model]].

## Related Architecture Concepts

[[Temporal Data Management]].

## Related Controls

None.

## Verification Notes

Feature details paraphrased from general knowledge; verify against the standard or authoritative secondary literature.
