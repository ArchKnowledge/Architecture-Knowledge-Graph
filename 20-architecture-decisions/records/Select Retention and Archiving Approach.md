---
id: DA-ADR-0028
type: decision
title: Select Retention and Archiving Approach
domain: Data Lifecycle
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
evidence:
  - {type: source-check, ref: "GDPR, article 5(1)(e)", date: 2026-12-30, note: "Grade A for personal data in the European Union. Supports: personal data may be stored longer when it is processed solely for archiving in the public interest, for research or for statistics, with safeguards. Read in an unofficial copy of the text. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing what happens to data when it is no longer in daily use — keep it at hand, archive it, make it anonymous or delete it.
aliases:
- Data Retention Policy
- Archiving Strategy
- Deletion Policy
decision_status: proposed
decided-by:
- '[[Data Owner]]'
supported-by:
- '[[Retention and Archiving Decision Tree]]'
decides:
- '[[Retention Period]]'
constrained-by:
- '[[GDPR]]'
---

# Select Retention and Archiving Approach

## Context

Data that is no longer in daily use stays behind in systems. Laws say how long some data must be kept, and how long personal data may be kept. Decision archetype.

## Problem

What happens to a certain kind of data when its daily use ends?

## Options

1. [[Old Data Kept in Place]], divided by age
2. [[Separate Archive]], with an end date, or for good when a rule asks for that
3. [[Anonymisation]], which keeps the figures but not the persons
4. [[Deletion on Schedule]]

A [[Legal Hold]] goes before all four, for as long as it lasts.

## Evaluation Criteria

Duties to keep and to delete; how often and how quickly people need the data; costs; what is lost for good; what happens to people when the data leaks.

## Trade-offs

What you delete cannot leak, and cannot come back. An archive is cheap, but slow, and has to be looked after for as long as it exists. Keeping data in place is easy for users, and makes it easy to forget that it has to go one day.

## Decision

Pending — per context. Decide per kind of data, not per system: one system often holds data with different periods.

## Consequences

- Each kind of data has a written [[Retention Period]], with an owner.
- Also when data is archived or kept in place, it is deleted at the end. The only exception is data that must be kept for good, such as the records that a government selects for a public archive. Write down which rule says so.
- Copies follow the same rule: reports, exports, test systems and backups.

## Assumptions

- Somebody who knows the law has said which duties apply. This decision does not replace that advice.

## Constraints

- The laws of each country in which the organisation works.
- Stores in which single records cannot be deleted; see [[Crypto-Shredding]].

## Related Architecture

- [[Data Lifecycle]]
- [[Select Historical Data Strategy]]: which history is kept while the data is in use.
- [[Select Personal Data Protection Technique]]

## Open Questions

- How long may deleted personal data stay in backups? Organisations let old backups expire and delete again after a restore. Whether that is enough is a question for the [[Privacy Specialist]].
