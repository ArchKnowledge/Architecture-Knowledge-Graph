---
id: DA-TEC-0016
type: technology
title: OpenLineage
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "OpenLineage, About OpenLineage, version 1.56.0, https://openlineage.io/docs/"
evidence:
  - {type: source-check, ref: "OpenLineage, About", date: 2026-12-24, note: "Grade A for the product itself. Supports: a common way to describe runs, jobs and data sets, with integrations for several tools, and Marquez as the reference implementation. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenLineage, About OpenLineage, read again", date: 2026-12-31, note: "Grade A for the standard itself. Supports: the specification is open, and systems can use and extend it. That other work stays invisible follows from this. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Open standard with which data processing tools report which data they read and wrote.
vendor: LF AI & Data Foundation (open standard)
technology_version: version 1.56 was read
lifecycle_status: current
implements:
- '[[Metadata Harvesting]]'
---

# OpenLineage

## Purpose

Collect the origin of data while it is processed, instead of writing it down afterwards.

## Capabilities

- Describes each run of a job, with the data it used and made.
- Works with several tools, among them Apache Airflow, Apache Spark, Apache Flink, dbt and Trino.

## Limitations

- It describes how tools report. You still need a place that saves and shows it.
- Work that is done outside these tools stays invisible, unless you let your own programs report it.

## Architecture Role

Source of [[Data Lineage]] for a metadata collection.

## Applicable Patterns

[[Metadata Harvesting]]

## Alternatives

Reading query logs; connectors of a catalogue product.

## Integration

Tools send their reports to an address that you choose.

## Verification Notes

An example of the pattern, not a recommendation.
