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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "PostgreSQL Anonymizer documentation, Dynamic masking, https://postgresql-anonymizer.readthedocs.io/en/stable/dynamic_masking/"
  - "PostgreSQL Anonymizer documentation, Masking functions, https://postgresql-anonymizer.readthedocs.io/en/stable/masking_functions/"
evidence:
  - {type: source-check, ref: "PostgreSQL Anonymizer, Dynamic masking", date: 2026-12-24, note: "Grade A for the product itself. Supports: hiding data from chosen database roles, while other roles still see the original. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL Anonymizer, Masking functions, pseudonymization and generic hashing", date: 2026-12-26, note: "Grade A for the product itself. Supports: functions that always give the same replacement for the same person, with a secret salt that is empty unless you set it, and the warning that the result is still personal data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source extension that hides sensitive values from chosen users of PostgreSQL.
vendor: PostgreSQL Anonymizer project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Data Masking]]'
- '[[Pseudonymisation]]'
---

# PostgreSQL Anonymizer

## Purpose

Show sensitive columns only to the people who need them.

## Capabilities

- Hides columns from chosen roles, while the stored data stays complete.
- Replaces a name by the same made-up name each time, so that records of one person stay together.
- Keeps the masking rules in the definition of the table.

## Limitations

- Works only inside PostgreSQL. A copy or export needs its own rules.
- The secret for replacing names is empty until you set it. Set it, and keep it away from the people who use the data.
- The name says anonymous, but masked data is often still personal data; see [[Anonymisation]].

## Architecture Role

Rule inside a [[PostgreSQL]] database.

## Applicable Patterns

[[Data Masking]], [[Pseudonymisation]]

## Alternatives

Views that leave columns out; masking in the application or in the data platform.

## Integration

Works for every program that connects with a masked role.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
