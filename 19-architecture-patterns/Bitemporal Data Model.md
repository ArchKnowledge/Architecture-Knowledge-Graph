---
id: DA-PAT-0001
type: pattern
title: Bitemporal Data Model
domain: Data Modeling
layer:
- information
- logical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.5.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Kulkarni & Michels, Temporal features in SQL:2011, SIGMOD Record 41(3), 2012, pp. 34-43, https://doi.org/10.1145/2380776.2380786"
  - "Fowler, Bitemporal History, 2021, https://martinfowler.com/articles/bitemporal-history.html"
  - "PostgreSQL 18 documentation, CREATE TABLE, https://www.postgresql.org/docs/18/sql-createtable.html"
evidence:
  - {type: source-check, ref: "Kulkarni & Michels 2012, sections 2.1 and 2.4", date: 2026-12-23, note: "Grade B. Supports the central claim: both periods on one row, the user supplies valid time, the system sets transaction time and keeps the earlier row, periods are closed-open. Advantages, disadvantages and when to use are not covered. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler 2021, Using Bitemporality", date: 2026-12-28, note: "Grade C. Supports: useful when changes are backdated; better avoided otherwise, because it complicates a system; keeping the input data with the action can be enough for an audit. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL 18, CREATE TABLE, WITHOUT OVERLAPS", date: 2026-12-30, note: "Grade A for PostgreSQL. Supports: a unique or primary key can require that periods with the same key do not overlap. It says nothing about gaps. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.5.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/197", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Record both valid time and transaction time for each fact so that any past state can be reconstructed as it was true and as it was known.
aliases:
- Bitemporal Model
realizes:
- '[[Temporal Data Management]]'
alternative-to:
- '[[System-Versioned History Table]]'
- '[[Event Sourcing]]'
- '[[Slowly Changing Dimension Type 2]]'
constrained-by:
- '[[SQL Standard Temporal Support]]'
---

# Bitemporal Data Model

## Problem

The business must answer "what was true at time T?" **and** "what did we believe at time T′ about time T?" — for example after retroactive corrections.

## Context

Regulated domains (insurance, finance, public registers, HR/payroll) where corrections are backdated and decisions must be reproducible.

## Forces

- Retroactive corrections must not destroy what was previously known.
- Queries must stay understandable.
- Storage and write complexity grow with two time dimensions.

## Solution

Every versioned fact carries two periods: a **valid-time** period `[valid_from, valid_to)` maintained by the application, and a **transaction-time** period `[recorded_from, recorded_to)` maintained by the system. Updates never overwrite: they close the current transaction-time period and insert new rows.

## Architecture

```text
Entity key | attributes | valid_from | valid_to | recorded_from | recorded_to
```

Queries filter on both periods ("as of valid date V, as known at T"). The information model states which entities/attributes are bitemporal; the physical model may combine an application-time period with a [[System-Versioned History Table]].

## Advantages

- Full reproducibility of past decisions and reports.
- Clean handling of backdated corrections.

## Disadvantages

- Complex writes (period splitting) and queries.
- Higher storage.
- Many tools and developers are unfamiliar with it.

## Risks

- Incorrect period maintenance creates gaps or overlaps; needs constraints and tests. Some databases can block overlapping periods themselves, such as [[PostgreSQL]] from version 18. A gap is still found only by a test.
- Uniform application to all entities over-engineers the model.
- Old versions keep personal data. A request for erasure (article 17 of the [[GDPR]]) can also concern them, so plan how to delete or change old versions.

## When to Use

- Retroactive changes are common **and** reproducibility of past knowledge is required.

## When Not to Use

- Corrections are not backdated → [[System-Versioned History Table]]. For a report, keep the figures it used.
- Only an audit of changes is required → [[System-Versioned History Table]] or audit log.
- Only analytical history of attribute changes → [[Slowly Changing Dimension Type 2]].

## Alternatives

[[System-Versioned History Table]], [[Event Sourcing]], [[Slowly Changing Dimension Type 2]].

## Examples

- A policy premium is corrected in March with effect from January; the January invoice run can still be reproduced as it was.

## Related Decisions

- [[Select Historical Data Strategy]]
- [[Database History Pattern Decision Tree]]
