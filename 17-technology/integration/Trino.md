---
id: DA-TEC-0014
type: technology
title: Trino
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
  - "Trino, Use cases, version 484, https://trino.io/docs/current/overview/use-cases.html"
evidence:
  - {type: source-check, ref: "Trino, Use cases", date: 2026-12-24, note: "Grade A for the product itself. Supports: queries over many kinds of sources, made for analysis and not for daily transactions. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source engine that queries several sources with SQL, without first copying the data.
vendor: Trino community (open source)
technology_version: version 484 was read
lifecycle_status: current
implements:
- '[[Data Virtualization]]'
---

# Trino

## Purpose

Ask one question over data in different places.

## Capabilities

- Queries relational databases, files and other sources with SQL.
- Spreads a query over several servers.

## Limitations

- Not a database for daily work, as the project says itself.
- A slow or busy source makes the whole question slow.*

## Architecture Role

Query layer above existing sources.

## Applicable Patterns

[[Data Virtualization]], [[Data Lakehouse]]

## Alternatives

Copy the data first; see [[Select Data Integration Style]].

## Integration

Connects to each source with its own connector.

## Verification Notes

An example of the pattern, not a recommendation. The limitations marked with * come from general knowledge and were not checked. Support dates were not looked up.
