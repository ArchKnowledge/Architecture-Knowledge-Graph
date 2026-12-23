---
id: DA-STD-0010
type: standard
title: SQL Standard Temporal Support
domain: Standards & Regulations
status: proposed
quality: draft
confidence: medium
epistemic_status: external-standard
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "Kulkarni & Michels, Temporal features in SQL:2011, SIGMOD Record 41(3), 2012, https://sigmodrecord.org/publications/sigmodRecord/1209/pdfs/07.industry.kulkarni.pdf"
evidence:
  - {type: source-check, ref: "Kulkarni & Michels 2012, sections 1 and 2", date: 2026-12-23, note: "Grade B. Supports: SQL:2011 appeared in December 2011, with periods, application-time period tables for valid time, system-versioned tables for transaction time, and queries with FOR SYSTEM_TIME AS OF. Does not cover later editions. Checked by an AI assistant."}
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

The features were read in an article by two people from IBM who describe the standard, not in the standard itself. Later editions of SQL were not checked.
