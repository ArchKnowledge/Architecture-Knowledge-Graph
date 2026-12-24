---
id: DA-TEC-0027
type: technology
title: PostgreSQL Anonymizer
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
  - "PostgreSQL Anonymizer documentation, Dynamic masking, https://postgresql-anonymizer.readthedocs.io/en/stable/dynamic_masking/"
evidence:
  - {type: source-check, ref: "PostgreSQL Anonymizer, Dynamic masking", date: 2026-12-24, note: "Grade A for the product itself. Supports: hiding data from chosen database roles, while other roles still see the original. Checked by an AI assistant."}
summary: Open-source extension that hides sensitive values from chosen users of PostgreSQL.
vendor: PostgreSQL Anonymizer project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Data Masking]]'
---

# PostgreSQL Anonymizer

## Purpose

Show sensitive columns only to the people who need them.

## Capabilities

- Hides columns from chosen roles, while the stored data stays complete.
- Keeps the masking rules in the definition of the table.

## Limitations

- Works only inside PostgreSQL. A copy or export needs its own rules.
- The name says anonymous, but masked data is often still personal data; see [[Anonymisation]].

## Architecture Role

Rule inside a [[PostgreSQL]] database.

## Applicable Patterns

[[Data Masking]]

## Alternatives

Views that leave columns out; masking in the application or in the data platform.

## Integration

Works for every program that connects with a masked role.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
