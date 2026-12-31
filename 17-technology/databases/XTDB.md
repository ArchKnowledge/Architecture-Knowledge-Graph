---
id: DA-TEC-0029
type: technology
title: XTDB
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "XTDB documentation, What is XTDB, https://docs.xtdb.com/intro/what-is-xtdb.html"
evidence:
  - {type: source-check, ref: "XTDB, What is XTDB", date: 2026-12-24, note: "Grade A for the product itself. Supports: an open-source database that keeps for each row when it was stored and when it was valid. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source database that keeps two timelines for all data.
vendor: XTDB project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Bitemporal Data Model]]'
---

# XTDB

## Purpose

Show data as it was, and as it was known, on any day.

## Capabilities

- Records when a row was stored, and when it was valid.
- Is made for applications, and also answers questions for reports.

## Limitations

- Less common than general databases, so fewer people know it.
- You can also build this model in a database that you already have.

## Architecture Role

Database of an application that must explain its past.

## Applicable Patterns

[[Bitemporal Data Model]]

## Alternatives

Two pairs of dates in a [[Relational Database]]; [[SQL Server Temporal Tables]] for one of the two timelines.

## Integration

Runs on the Java platform.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
