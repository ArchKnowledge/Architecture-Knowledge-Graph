---
id: DA-ADR-0029
type: decision
title: Select Record Matching Approach
domain: Master Data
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
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/189", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/247", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
summary: Reusable decision record for choosing how to find out which records are about the same person, organisation or thing — by a shared number, with rules, with a score, and with or without people who check.
aliases:
- Entity Resolution Strategy
- Deduplication Approach
- Customer Matching
decision_status: proposed
decided-by:
- '[[Data Owner]]'
supported-by:
- '[[Record Matching Decision Tree]]'
decides:
- '[[Record Matching]]'
---

# Select Record Matching Approach

## Context

The same customer, supplier or product is in several systems, or several times in one. Before you can bring the records together, you have to know which ones belong together. Decision archetype.

## Problem

How do we decide that two records are about the same person, organisation or thing?

## Options

1. [[Matching on a Shared Identifier]]
2. [[Matching with Fixed Rules]]
3. [[Matching by Score]]
4. [[Small Job by Hand]]: people compare the records once

With each of them, [[Human Review of Doubtful Matches]] can be added. Option 1 often needs option 2 or 3 as well, for the records without the number.

## Evaluation Criteria

False matches; missed matches; can you explain a link; how well it deals with mistakes and empty fields; how much work it is.

## Trade-offs

Rules are easy to explain, but miss records with a typing mistake. A score finds more, but needs somebody who understands and tests it. People prevent false matches, but cost time each week. For a short list and only once, they need no program at all.

## Decision

Pending — per context. Decide per kind of record: suppliers may have a number, while customers do not.

## Consequences

- The [[Data Owner]] says which mistake is worse, a false match or a missed one.
- Links are saved next to the original records, and can be undone.
- The quality is measured again when a source is added or changes.

## Assumptions

- There is a set of real pairs that people have judged, to test with.

## Constraints

- For data about people, you need a lawful reason to link the records; see [[GDPR]].

## Related Architecture

- [[Master Data Hub]] and [[Select Master Data Hub Style]]: where the linked records come together.
- [[Golden Record]]: which value wins after the match.
- [[Select Identifier Strategy]]: prevents part of this work for new records.

## Open Questions

- Should a program that learns from examples be a separate option? The sources say that the methods overlap, and that large comparisons are missing. It is now part of [[Matching by Score]].
