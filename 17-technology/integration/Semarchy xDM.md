---
id: DA-TEC-0037
type: technology
title: Semarchy xDM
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
  - "Semarchy xDM documentation, version 2025.1, Design a data hub, https://www.semarchy.com/doc/semarchy-xdm/xdm/latest/Design/app-builder/design-a-data-hub.html"
evidence:
  - {type: source-check, ref: "Semarchy xDM 2025.1, Design a data hub", date: 2026-12-26, note: "Grade A for the product itself. Supports: a hub for master and reference data, with rules for quality, for finding records that belong together and for choosing the surviving value, and screens in which people correct the result. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Commercial product for managing master data in a hub.
vendor: Semarchy
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Master Data Hub]]'
---

# Semarchy xDM

## Purpose

Bring records about the same customer, product or supplier together, and keep one agreed version.

## Capabilities

- Finds records that belong together.
- Builds the agreed record with rules that you set.
- Gives data stewards screens to check and correct.

## Limitations

- Commercial product with a licence.
- The product does not decide which source is right. The business has to agree on those rules first.

## Architecture Role

Hub between the systems that create master data and those that use it.

## Applicable Patterns

[[Master Data Hub]]

## Alternatives

Another product for master data; [[Splink]], when you only need to find matching records.

## Integration

Systems deliver records to the hub, and get the agreed records back.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
