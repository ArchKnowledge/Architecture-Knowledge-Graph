---
id: DA-TEC-0022
type: technology
title: Splink
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Splink documentation, https://moj-analytical-services.github.io/splink/"
evidence:
  - {type: source-check, ref: "Splink, introduction", date: 2026-12-24, note: "Grade A for the product itself. Supports: matching records without a shared number by calculating how likely a match is, with the Fellegi-Sunter model, in Python or on Spark. Checked by an AI assistant."}
  - {type: source-check, ref: "Splink documentation, home page, read again", date: 2026-12-31, note: "Grade A for the product itself. Supports: version 5 is the current one, and the documentation of version 4 is kept apart. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Open-source Python library that calculates how likely it is that two records are about the same thing.
vendor: Splink project (open source, started at the UK Ministry of Justice)
technology_version: Splink 5
lifecycle_status: current
implements:
- '[[Matching by Score]]'
---

# Splink

## Purpose

Match records of people or companies when there is no shared number.

## Capabilities

- Gives each pair of records a score.
- Needs no examples of right matches to start.
- Shows in charts why a pair gets its score.

## Limitations

- You choose from which score records are the same.
- It finds pairs, and does not manage the merged records.

## Architecture Role

Matching step before a [[Master Data Hub]] or a report.

## Applicable Patterns

[[Matching by Score]]

## Alternatives

Matching in a product for master data; [[Matching with Fixed Rules]] when that is enough.

## Integration

Runs in Python on one computer, or on a cluster for very large sets.

## Verification Notes

An example of the pattern, not a recommendation. Support dates were not looked up.
