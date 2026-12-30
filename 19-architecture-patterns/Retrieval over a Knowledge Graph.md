---
id: DA-PAT-0041
type: pattern
title: Retrieval over a Knowledge Graph
domain: Data Platforms
layer:
- information
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Edge et al., From Local to Global: A GraphRAG Approach to Query-Focused Summarization, 2025 version, https://arxiv.org/abs/2404.16130"
  - "Han et al., RAG vs. GraphRAG: A Systematic Evaluation and Key Insights, https://arxiv.org/abs/2502.11371"
evidence:
  - {type: source-check, ref: "Edge et al. 2025, abstract", date: 2026-12-23, note: "Grade A for the method, as its origin, with a preprint as text. Supports: for questions about a whole collection, a graph with summaries gave more complete and varied answers than fetching passages. Judged by a language model. Checked by an AI assistant."}
  - {type: source-check, ref: "Han et al., RAG vs. GraphRAG", date: 2026-12-30, note: "Grade C, read as a preprint. Supports: passages do better on single, detailed questions and a graph on questions that combine facts; a graph often costs more to build, to search and to store; and combining both improved the results. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/215", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Store things and their connections in a graph, and let the model follow the connections or use summaries of groups.
realizes:
- '[[Grounding]]'
aliases:
- GraphRAG
- Graph-Based Retrieval
---

# Retrieval over a Knowledge Graph

## Problem

The answer is not in one passage. It follows from connections between many facts, or from the collection as a whole.

## Context

Questions such as "which systems are affected if this supplier stops?" or "what are the main themes in these reports?"

## Forces

- Better answers to connected questions vs. a graph that has to be built and maintained.

## Solution

Describe the things and their connections in a graph, with a reference to the source of each connection. Follow the connections from the subject of the question. For questions about the whole, prepare summaries of groups that belong together. A model can help to extract the graph from text, but its mistakes end up in the graph.

## Architecture

```text
Documents and records → things and connections (with source) → graph
Question → start in the graph → connected facts → model → answer with references
```

## Advantages

- Can show the path from question to answer.
- Handles questions that cross documents.

## Disadvantages

- More work to build and to keep up to date. It often costs more and is slower too.
- Needs agreement on what the things are.

## Risks

- A wrong connection leads to a convincing wrong answer.

## When to Use

- Many questions are about connections or about the whole, or a maintained graph already exists.

## When Not to Use

- The answer usually stands in one passage → [[Retrieval from Documents]]. That also does better on questions about details. When both kinds of question occur, combining the two can help.

## Alternatives

[[Retrieval from Documents]].

## Examples

- This knowledge base: an assistant follows the links from a decision to its options and their sources.

## Related Decisions

- [[Select How AI Answers Are Grounded]]
