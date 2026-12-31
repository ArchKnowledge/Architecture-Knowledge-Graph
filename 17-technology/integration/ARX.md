---
id: DA-TEC-0033
type: technology
title: ARX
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
  - "ARX, Overview, https://arx.deidentifier.org/overview/"
evidence:
  - {type: source-check, ref: "ARX, Overview", date: 2026-12-26, note: "Grade A for the product itself. Supports: removing direct identifiers, making other fields less precise until the data meets a chosen privacy model such as k-anonymity, and estimating the risk that people can still be recognised. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source tool that makes a table with personal data anonymous and measures the risk that is left.
vendor: ARX developers (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Anonymisation]]'
---

# ARX

## Purpose

Prepare a table with data about people, so that it can be shared or studied.

## Capabilities

- Removes names and other direct identifiers.
- Makes values less precise, such as an age group instead of an age.
- Estimates how likely it is that somebody can still be recognised, and how useful the result still is.

## Limitations

- Works on tables, and not on free text or images.
- You choose the privacy model and the limit. The tool cannot decide what is safe enough.
- A good score does not prove that data is anonymous for the law. Let a privacy specialist look at it.

## Architecture Role

Step between the data with persons and the place where it is shared.

## Applicable Patterns

[[Anonymisation]]

## Alternatives

Sharing only totals; [[Pseudonymisation]], when somebody must be able to go back to the person.

## Integration

A desktop program for a person, or a Java library inside a process.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
