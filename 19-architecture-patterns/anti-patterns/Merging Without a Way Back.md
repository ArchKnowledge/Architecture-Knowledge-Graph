---
id: DA-APT-0017
type: anti-pattern
title: Merging Without a Way Back
domain: Master Data
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Doidge, Christen & Harron, Quality assessment in data linkage, UK Government Analysis Function and Office for National Statistics, 2021, https://www.gov.uk/government/publications/joined-up-data-in-government-the-future-of-data-linking-methods/quality-assessment-in-data-linkage"
  - "Splink documentation, Linked data as graphs, https://moj-analytical-services.github.io/splink/topic_guides/theory/linked_data_as_graphs.html"
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
evidence:
  - {type: source-check, ref: "Doidge, Christen & Harron 2021", date: 2026-12-24, note: "Grade B. Supports: a mistake can turn the records of several people into one, or split the records of one person, and what that means has to be considered for each use. Checked by an AI assistant."}
  - {type: source-check, ref: "Splink, Linked data as graphs", date: 2026-12-24, note: "Grade A for Splink, grade C in general. Supports: linked records form groups, and one link more or less can join or split a whole group. Checked by an AI assistant."}
  - {type: source-check, ref: "GDPR, article 5(1)(d)", date: 2026-12-24, note: "Grade A for personal data in the European Union. Supports: personal data has to be correct, and wrong data has to be corrected or deleted. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good, without changes, given on a short description. Whether the reviewer read the whole page was not asked."}
summary: Records that look the same are merged into one, and the originals are thrown away, so a mistake can never be undone.
aliases:
- Irreversible Merge
- Destructive Deduplication
---

# Merging Without a Way Back

## Problem

Matching is seen as a clean-up: two records in, one record out.

## Symptoms

- A customer sees the orders of somebody else with the same name.
- Nobody can say from which records a customer was made.
- An employee types in the lost data again by hand.

## Root Causes

- A list without duplicates is the goal, instead of a link that can be checked.
- The matching is thought to be always right.

## Consequences

- Data of one person is shown to another, which may be a data breach.
- Wrong data cannot be put right, while the [[GDPR]] requires that for personal data.
- One wrong link can pull many other records along.

## Detection

- Ask to have one merge undone, and see whether anybody can.
- Look at the customer with the most original records.

## Remediation

- Keep the original records, and save the link next to them: which records, which rule or score, when, and by whom.
- Make "split again" a normal function, and pass a split on to all systems that received the merge.
- Remember which records are *not* the same, so that they are not merged again tomorrow.

## Alternative Patterns

[[Matching on a Shared Identifier]], [[Matching with Fixed Rules]], [[Matching by Score]], [[Human Review of Doubtful Matches]]. In a [[Master Data Hub]], the originals stay in the sources.

## When It May Be Acceptable

Exact copies, in which every field is the same, for example after a file was loaded twice.
