---
id: DA-CON-0042
type: concept
title: Record Matching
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Doidge, Christen & Harron, Quality assessment in data linkage, UK Government Analysis Function and Office for National Statistics, 2021, https://www.gov.uk/government/publications/joined-up-data-in-government-the-future-of-data-linking-methods/quality-assessment-in-data-linkage"
  - "Winkler, Overview of Record Linkage and Current Research Directions, U.S. Census Bureau, Research Report Series, Statistics 2006-2, https://www.census.gov/content/dam/Census/library/working-papers/2006/adrm/rrs2006-02.pdf"
evidence:
  - {type: source-check, ref: "Doidge, Christen & Harron 2021", date: 2026-12-24, note: "Grade B. Supports: the aim is to decide for each pair of records whether they belong to the same person or thing; there are three kinds of methods, based on rules, on scores and on machine learning, and they overlap; the two kinds of errors are false links and missed links. Checked by an AI assistant."}
  - {type: source-check, ref: "Winkler 2006", date: 2026-12-24, note: "Grade B. Supports: matching finds duplicates when there is no unique identifier, mainly with names, addresses and other fields; names for the same work differ per field. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
aliases:
- Entity Resolution
- Record Linkage
- Identity Resolution
- Deduplication
definition: Deciding whether two or more records are about the same person, organisation or thing.
maturity: 1
distinct-from:
- '[[Golden Record]]'
related-to:
- '[[Master Data]]'
---

# Record Matching

## Definition

Record Matching is deciding whether two or more records are about the same person, organisation or thing.

## Explanation

"J. Smith, Mill Lane 4" and "Jane Smith, 4 Mill Ln" may be one customer or two. No method is always right. There are two kinds of mistakes, and fewer of one usually means more of the other:

| Mistake | What happens | Example of harm |
|---|---|---|
| False match | Two people become one | A patient gets the medicine of another |
| Missed match | One person stays two | A customer gets the same letter twice |

Which mistake is worse depends on the use, not on the technique. Decide that first.

Most matching has the same steps: write the fields in the same way, choose which pairs are worth comparing, compare them, decide, and keep the result as a link between the records.

For a few hundred records, once, you need no program: people can compare them; see [[Small Job by Hand]]. [[Select Record Matching Approach]] helps to choose.

## Distinctions

- Record Matching ≠ [[Golden Record]]. Matching decides *that* records belong together. The rules for a golden record then decide *which value* wins.
- Matching ≠ merging. You can link records and leave them as they are; see [[Merging Without a Way Back]].

## Examples

- A web shop and its call centre each have a list of customers. Matching shows which ones are on both.

## Open Questions

- The names differ per field: record linkage in statistics, entity resolution in computer science and deduplication within one list. This knowledge base treats them as one concept.
