---
id: DA-TEC-0035
type: technology
title: AWS Clean Rooms
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-26
updated: 2026-12-31
sources:
  - "AWS documentation, What is AWS Clean Rooms?, https://docs.aws.amazon.com/clean-rooms/latest/userguide/what-is.html"
  - "AWS documentation, Analysis rules, https://docs.aws.amazon.com/clean-rooms/latest/userguide/analysis-rules.html"
evidence:
  - {type: source-check, ref: "AWS Clean Rooms, What is", date: 2026-12-26, note: "Grade A for the product itself. Supports: partners analyse their data together without showing each other the underlying records. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS Clean Rooms, Analysis rules", date: 2026-12-26, note: "Grade A for the product itself. Supports: each owner sets rules on its own table for how it can be analysed. Without a rule the table cannot be queried, and when rules differ the stricter one counts. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Cloud service in which organisations analyse their data together without showing it to each other.
vendor: Amazon Web Services (cloud service)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Data Clean Room]]'
---

# AWS Clean Rooms

## Purpose

Answer a question about the data of two organisations, while neither sees the records of the other.

## Capabilities

- Each owner decides which analyses are allowed on its table.
- Can demand a minimum size of each group in the result.
- Reads the data where it is stored.

## Limitations

- Every partner needs an account at the same supplier to take part.
- The rules prevent some misuse, and not all. Agree on paper too which questions may be asked.

## Architecture Role

Closed environment between two or more organisations.

## Applicable Patterns

[[Data Clean Room]]

## Alternatives

A trusted third party; a comparable service of another supplier.

## Integration

The owners register their tables, set the rules and invite each other.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
