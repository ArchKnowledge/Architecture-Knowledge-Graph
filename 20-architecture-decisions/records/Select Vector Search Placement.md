---
id: DA-ADR-0037
type: decision
title: Select Vector Search Placement
domain: Data Platforms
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
  - "Morris et al., Text Embeddings Reveal (Almost) As Much As Text, EMNLP 2023, arXiv:2310.06816, https://arxiv.org/abs/2310.06816"
evidence:
  - {type: source-check, ref: "Morris et al. 2023, abstract", date: 2026-12-30, note: "Grade B. Supports: a method recovered 92% of texts of 32 tokens exactly from their vectors, and full names from a set of clinical notes. For two models, and short texts. Only the abstract was read. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing where vectors for search by meaning are stored and compared.
aliases:
- Vector Store Selection
- Vector Database or Existing Database
decision_status: proposed
decided-by:
- '[[Solution Architect]]'
supported-by:
- '[[Vector Search Placement Decision Tree]]'
depends-on:
- '[[Select How AI Answers Are Grounded]]'
decides:
- '[[Data Store]]'
---

# Select Vector Search Placement

## Context

A computer model can turn text or pictures into a row of numbers, a vector. Things with a similar meaning get similar vectors, so you can search by meaning. Decision archetype. The field changes fast: check the reasoning again every year.

## Problem

Where do we store and compare the vectors?

## Options

1. [[Compare All Vectors]]
2. [[Vectors in the Existing Database]]
3. [[Vectors in the Search Index]]
4. [[Separate Vector Database]]

Sometimes the answer is: not yet, because search by words is good enough. Not an option without a test: [[Search by Meaning Alone]].

## Evaluation Criteria

Finds exact words and codes too; always up to date; room to grow; few extra systems; quick to start.

## Trade-offs

The fewer systems, the less can run behind or leak. A separate database is only worth its work when a test shows that the rest is too slow.

## Decision

Pending — per use. Collect fifty real questions with the right answers first. They show whether search by meaning helps at all, and which option finds enough.

## Consequences

- Another model means that all vectors have to be calculated again. Keep the text, and write down which model you used.
- Protect vectors as well as the text itself: in one study, short texts could often be recovered exactly from their vectors. Vectors of personal data are treated as personal data here: the same rights, and deleted together with the source.

## Assumptions

- The border of about a hundred thousand passages in the tree is this knowledge base's own rough choice. In our own test, comparing one question with 100,000 made-up vectors of 768 numbers took about 7 milliseconds on a server with four processors, and 300 MB of memory. It depends on the length of the vectors, on your computer and on how many people search at the same time.

## Constraints

- Where the model may run, and whether text may leave the organisation to be turned into vectors.

## Related Architecture

- [[Select How AI Answers Are Grounded]]: decides first whether you need to look things up in text.
- [[Select Data Store]]
- [[Search by Keyword Before Adding Embeddings]]: how this knowledge base made the choice for itself.
