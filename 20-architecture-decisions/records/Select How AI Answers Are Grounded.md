---
id: DA-ADR-0019
type: decision
title: Select How AI Answers Are Grounded
domain: Data Platforms
layer:
- information
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-23
updated: 2026-12-31
sources:
  - "Google, People + AI Guidebook, User Needs and Defining Success, https://pair.withgoogle.com/chapter/user-needs/"
  - "Google, Rules of Machine Learning, rule 1, https://developers.google.com/machine-learning/guides/rules-of-ml"
evidence:
  - {type: source-check, ref: "Google, People + AI Guidebook, on unique value", date: 2026-12-31, note: "Grade C, a supplier of AI, here advising against its use. Supports: a solution with rules often works as well as AI, and is easier to build, explain and maintain. Checked by an AI assistant."}
  - {type: source-check, ref: "Google, Rules of Machine Learning, rule 1", date: 2026-12-31, note: "Grade C. Supports: do not be afraid to start without machine learning. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/247", note: "Prepared by an AI assistant. Verdict: good, given on a description. The reviewer saw one small situation with the advice before and after, not the wording of the new question."}
summary: Reusable decision record for choosing how an AI assistant gets its facts, from documents, a knowledge graph, queries on data, or all sources in the prompt.
aliases:
- RAG or Knowledge Graph
- AI Knowledge Access
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[AI Grounding Decision Tree]]'
depends-on:
- '[[Meaning Before Representation]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select How AI Answers Are Grounded

## Context

An AI assistant must answer questions about the organisation. Decision archetype. The field changes fast: check the reasoning again every quarter.

## Problem

Where does the assistant get its facts, so that people can check the answers?

## Options

First ask whether you need an assistant at all. When people mostly want to find a text or see a known figure, a good search page or a fixed report is enough. If you do need one:

1. [[Retrieval from Documents]]
2. [[Retrieval over a Knowledge Graph]]
3. [[Questions Turned into Queries]]
4. [[All Sources in the Prompt]]
5. A combination: queries for figures, and one of the others for texts

In all cases: [[Answers Within User Rights]]. Not an option for facts: [[Training a Model to Teach It Facts]].

## Evaluation Criteria

Right answers for the questions that are asked; traceable to a source; up to date; effort to build and maintain; room to grow.

## Trade-offs

A search page always gives the same answer, and people read the text itself. But it does not answer a question in somebody's own words. Documents are the usual start. A graph handles connections, and costs more to maintain. Queries are the only good way to get figures. Sending everything is simplest, for as long as it fits. A combination answers more kinds of questions, but the assistant then has to choose the right way for each question, and that choice needs a test too.

## Decision

Pending — per context. Collect fifty real questions first, with the right answers. They show which option fits, and they are the test afterwards.

## Consequences

The quality of the sources becomes visible in the answers. Old, double and contradictory documents have to be cleaned up.

## Assumptions

- The sources exist and someone looks after them.

## Constraints

- Access rules, privacy, and where the model may run.

## Related Architecture

- [[Governed Analytical Data Platform]]
