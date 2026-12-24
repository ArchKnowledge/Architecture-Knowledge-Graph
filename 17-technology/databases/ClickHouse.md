---
id: DA-TEC-0009
type: technology
title: ClickHouse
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
updated: 2026-12-24
sources:
  - "ClickHouse, What is ClickHouse?, https://clickhouse.com/docs/intro"
evidence:
  - {type: source-check, ref: "ClickHouse, What is ClickHouse?", date: 2026-12-24, note: "Grade A for the product itself. Supports: storage by column, SQL, meant for analysis; getting single rows is harder in this layout. Checked by an AI assistant."}
summary: Database that stores tables by column, for adding up very many rows quickly.
vendor: ClickHouse (open source, and a cloud service)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Column-Oriented Database]]'
---

# ClickHouse

## Purpose

Calculate totals over many millions of rows while someone waits.

## Capabilities

- SQL on tables that are stored by column.
- Reads only the columns that a question needs.

## Limitations

- Getting or changing single rows is harder than in a database that stores by row.
- The speeds that the supplier shows depend on its own example.

## Architecture Role

Database for analysis, filled from the daily systems.

## Applicable Patterns

[[Column-Oriented Database]], [[Dimensional Model]]

## Alternatives

Other databases that store by column; [[Data Lakehouse]].

## Integration

Load in groups of rows; see [[Batch Extract-Transform-Load]].

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
