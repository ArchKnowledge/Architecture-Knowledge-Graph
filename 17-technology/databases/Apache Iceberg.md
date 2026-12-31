---
id: DA-TEC-0002
type: technology
title: Apache Iceberg
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.1
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Apache Iceberg documentation, version 1.12.0, https://iceberg.apache.org/docs/latest/"
  - "Apache Iceberg, Table Spec, https://iceberg.apache.org/spec/"
  - "Apache Iceberg documentation, Maintenance, https://iceberg.apache.org/docs/latest/maintenance/"
evidence:
  - {type: source-check, ref: "Apache Iceberg documentation, introduction", date: 2026-12-23, note: "Grade A. Supports: open table format for several engines, time travel, schema evolution, hidden partitioning and changing the partitioning. The page describes version 1.12.0. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Iceberg, Table Spec, overview", date: 2026-12-23, note: "Grade A. Supports: a change replaces the metadata file in one atomic step, and a snapshot is the state of the table at some time. The limitations in this object were not checked. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Iceberg documentation, Maintenance, and Terms, Catalog", date: 2026-12-31, note: "Grade A. Supports the limitations: time travel uses snapshots, and expiring them is recommended; a catalog keeps track of the tables; small files have to be combined for some tables. That it is no history for the business follows from this. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Open table format for large analytic datasets providing snapshots, time travel, schema evolution and hidden partitioning on file/object storage.
vendor: Apache Software Foundation (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Layered Data Refinement]]'
- '[[Data Lakehouse]]'
---

# Apache Iceberg

## Purpose

Reliable, engine-independent tables on object storage for lakehouse architectures.

## Capabilities

- Snapshot-based commits with atomic table changes.
- Time travel to prior snapshots (technical, transaction-time-like).
- Schema evolution and partition evolution; hidden partitioning.
- Access from multiple processing engines via catalogs.

## Limitations

- Snapshot time travel is bounded by snapshot expiration and is not a business history model (no valid time).
- Requires a catalog and maintenance (compaction, snapshot expiry).

## Architecture Role

Storage/table layer of a [[Data Platform]]; physical layer of [[Layered Data Refinement]].

## Applicable Patterns

[[Data Lakehouse]], [[Layered Data Refinement]], [[Change Data Capture]] targets, [[Slowly Changing Dimension Type 2]] tables.

## Alternatives

Other open table formats; warehouse-native storage.

## Integration

Engines and catalogs vary; verify per environment.

## Verification Notes

No version pinned; capabilities stated at a general level.
