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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources: []
evidence: []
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
- Vectors of personal data are treated as personal data here: the same rights, and deleted together with the source.

## Assumptions

- The border of about ten thousand passages in the tree is this knowledge base's own rough choice. It depends on the length of the vectors and on your computer.

## Constraints

- Where the model may run, and whether text may leave the organisation to be turned into vectors.

## Related Architecture

- [[Select How AI Answers Are Grounded]]: decides first whether you need to look things up in text.
- [[Select Data Store]]
- [[Search by Keyword Before Adding Embeddings]]: how this knowledge base made the choice for itself.

## Open Questions

- Can somebody get the text back from its vector? That decides how carefully vectors must be protected. It has not been looked up yet.
