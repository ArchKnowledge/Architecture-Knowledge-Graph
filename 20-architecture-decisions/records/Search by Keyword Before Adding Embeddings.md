---
id: DA-ADR-0011
type: decision
title: Search by Keyword Before Adding Embeddings
domain: Foundations
layer:
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: annual
review_date: 2027-08-30
sources: []
evidence: []
summary: Let assistants search the knowledge graph by keyword, with a decision also findable by the words of its options, and offer a small embedding model as an optional extra now that a measurement shows that it is worth its cost.
decision_status: proposed
governed-by:
- '[[Knowledge Repository Governance]]'
depends-on:
- '[[Use Markdown and Git as the Initial Knowledge Store]]'
---

# Search by Keyword Before Adding Embeddings

## Context

An AI assistant searches the graph through the MCP server. People ask questions in other words than the graph uses, so a search on words alone misses some of them.

## Problem

Which search method gives an assistant the objects it needs, at an acceptable cost?

## Options

1. Keyword search, as it was.
2. Keyword search in which a decision is also found by the words of its options, and in which objects with more of the asked words go first.
3. Option 2 combined with a small embedding model (all-MiniLM-L6-v2) that runs locally.

BM25, a common ranking formula, and following relationships to neighbouring objects were also measured. Neither did better than option 2 at first. When the graph had grown to 195 objects, counting how often a word occurs, as BM25 does, did better. It is now part of option 2.

## Evaluation Criteria

Correct results on the question set, dependencies, start-up time, results that people can explain.

## Trade-offs

Measured on 23 December 2026 with the 70 questions of `question-set.yaml` that the graph covers. "Right" means that all objects a good answer must name are in the first five results, or that the right decision comes first.

| Option | First 40 questions | 30 questions written later | Right | Cost |
|---|---|---|---|---|
| 1. Keyword, as it was | 31 | 18 | 49 of 70 | none |
| 2. Keyword, improved | 32 | 24 | 56 of 70 | none |
| 3. With embeddings | 36 | 23 | 59 of 70 | a 90 MB model, a runtime library and about 4 seconds of indexing |

Measured again later that day, after 25 more objects and 9 more questions:

| Option | Right |
|---|---|
| 2. Keyword, improved further | 60 of 79 |
| 3. With embeddings | 67 of 79 |

After 14 more objects and 6 more questions, option 2 without counting repeated words fell to 63 of 85. With counting:

| Option | Right |
|---|---|
| 2. Keyword, repeated words counted | 64 of 85 |
| 3. With embeddings | 72 of 85 |

The lead of option 3 grew from 3 to 8 questions, while the graph grew from 156 to 195 objects.

With 204 objects, option 3 was built and measured in the tool itself, with a compressed version of the same model that gives the same results:

| Option | To explain something | To decide something | Right |
|---|---|---|---|
| 2. Keyword | 48 of 63 | 19 of 25 | 67 of 88 |
| 3. With embeddings | 55 of 63 | 19 of 25 | 74 of 88 |

The cost is now a 23 MB model instead of 90 MB, about 130 MB of libraries, and about 5 seconds at the first question.

## Decision

Proposed: option 2 for everyone, and option 3 as an optional extra for people who run the MCP server.

- Without the model, everything works as before, including all checks.
- The answer of the server says whether objects were found by words only or also by meaning.
- An object that is less similar than 0.2 is left out, so that the server can still find nothing. Eight questions on everyday subjects all stayed below that.

## Consequences

- The tooling stays small, and a result can be traced to words.
- Questions that share no words with the graph are still missed. Aliases that people really use help more than a new method.

## Assumptions

- The questions resemble real ones. They were written with AI assistance and the numbers are small, so a difference of a few questions can be chance.
- The later questions helped to choose between the variants, so they are no longer an independent test.

## Constraints

- Search must work offline, without an external service.

## Related Architecture

- [[Use Markdown and Git as the Initial Knowledge Store]]

## Open Questions

- With 203 objects, keyword search had 65 of 88 questions right, and with embeddings 74. Of the 25 decision questions, 18 were right (72%). Sixteen more variants of keyword search, with other weights for length and rare words, gave 17 to 19. Keyword search seems to have reached its limit.
- Keyword search gets worse as the graph grows, because more objects share the same words. If the model turns out to be easy to install, should it become the standard?
- Measure again when there are real questions from users, or when the graph has grown to several hundred objects.
