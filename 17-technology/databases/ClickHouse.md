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
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "ClickHouse, What is ClickHouse?, https://clickhouse.com/docs/intro"
evidence:
  - {type: source-check, ref: "ClickHouse, What is ClickHouse?", date: 2026-12-24, note: "Grade A for the product itself. Supports: storage by column, SQL, meant for analysis; getting single rows is harder in this layout. Checked by an AI assistant."}
  - {type: source-check, ref: "ClickHouse, What is ClickHouse", date: 2026-12-24, note: "Grade A for the product itself. Supports: a database made for analysis, as open-source software and as a cloud service. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Database that stores tables by column, for adding up very many rows quickly.
vendor: ClickHouse (open source, and a cloud service)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Data Warehouse]]'
- '[[Column-Oriented Database]]'
---

# ClickHouse

## Purpose

Calculate totals over many millions of rows while someone waits.

## Capabilities

- Can be the database under a data warehouse.
- SQL on tables that are stored by column.
- Reads only the columns that a question needs.

## Limitations

- Getting or changing single rows is harder than in a database that stores by row.
- The speeds that the supplier shows depend on its own example.

## Architecture Role

Database for analysis, filled from the daily systems.

## Applicable Patterns

[[Data Warehouse]], [[Column-Oriented Database]], [[Dimensional Model]]

## Alternatives

Other databases that store by column; [[Data Lakehouse]].

## Integration

Load in groups of rows; see [[Batch Extract-Transform-Load]].

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
