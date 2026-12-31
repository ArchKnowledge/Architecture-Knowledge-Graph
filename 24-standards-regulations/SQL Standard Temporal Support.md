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
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Kulkarni & Michels, Temporal features in SQL:2011, SIGMOD Record 41(3), 2012, https://sigmodrecord.org/publications/sigmodRecord/1209/pdfs/07.industry.kulkarni.pdf"
  - "PostgreSQL documentation, CREATE TABLE, https://www.postgresql.org/docs/current/sql-createtable.html"
evidence:
  - {type: source-check, ref: "Kulkarni & Michels 2012, sections 1 and 2", date: 2026-12-23, note: "Grade B. Supports: SQL:2011 appeared in December 2011, with periods, application-time period tables for valid time, system-versioned tables for transaction time, and queries with FOR SYSTEM_TIME AS OF. Does not cover later editions. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL documentation, CREATE TABLE", date: 2026-12-31, note: "Grade A for the product itself. Supports: a unique or primary key with a period, in which periods may not overlap. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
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

DBMS conformance varies per product and feature; check each product. For example, PostgreSQL can refuse periods of the same item that overlap (`WITHOUT OVERLAPS`), while [[SQL Server Temporal Tables]] only keep when a row changed in the database.

## Applicability

Physical realization of [[System-Versioned History Table]] and [[Bitemporal Data Model]].

## Related Architecture Concepts

[[Temporal Data Management]].

## Related Controls

None.

## Verification Notes

The features were read in an article by two people from IBM who describe the standard, not in the standard itself. Later editions of SQL were not checked.
