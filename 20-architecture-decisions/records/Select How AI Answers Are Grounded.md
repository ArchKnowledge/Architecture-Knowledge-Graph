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
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/183", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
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

1. [[Retrieval from Documents]]
2. [[Retrieval over a Knowledge Graph]]
3. [[Questions Turned into Queries]]
4. [[All Sources in the Prompt]]
5. A combination: queries for figures, and one of the others for texts

In all cases: [[Answers Within User Rights]]. Not an option for facts: [[Training a Model to Teach It Facts]].

## Evaluation Criteria

Right answers for the questions that are asked; traceable to a source; up to date; effort to build and maintain; room to grow.

## Trade-offs

Documents are the usual start. A graph handles connections, and costs more to maintain. Queries are the only good way to get figures. Sending everything is simplest, for as long as it fits. A combination answers more kinds of questions, but the assistant then has to choose the right way for each question, and that choice needs a test too.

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
