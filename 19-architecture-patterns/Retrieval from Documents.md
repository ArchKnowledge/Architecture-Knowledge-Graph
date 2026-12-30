---
id: DA-PAT-0040
type: pattern
title: Retrieval from Documents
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
  - "Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, 2021 version, https://arxiv.org/abs/2005.11401"
  - "Ovadia et al., Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs, 2024 version, https://arxiv.org/abs/2312.05934"
  - "Anthropic, Contextual Retrieval, 2024, https://www.anthropic.com/news/contextual-retrieval"
  - "Microsoft, Large language model end-to-end evaluation, https://learn.microsoft.com/en-us/azure/architecture/ai-ml/guide/rag/rag-llm-evaluation-phase"
evidence:
  - {type: source-check, ref: "Lewis et al. 2021, abstract and introduction", date: 2026-12-23, note: "Grade A for the method, as its origin. Supports: fetching passages gives more specific and factual text than the model alone, on the tasks tested. Checked by an AI assistant."}
  - {type: source-check, ref: "Ovadia et al. 2024, abstract and results", date: 2026-12-23, note: "Grade C, read as a preprint. Supports: fetching passages did better than extra training for adding facts, for three models in 2024. Checked by an AI assistant."}
  - {type: source-check, ref: "Anthropic, Contextual Retrieval", date: 2026-12-30, note: "Grade C, a supplier that tested its own approach. Supports: with context added to each passage, the search missed the right passages 35% less often, and 49% less often when words were searched as well. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Large language model end-to-end evaluation", date: 2026-12-30, note: "Grade C, a supplier. Supports: evaluate each step, from splitting and searching to the answer. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/215", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Look up the passages that fit the question, give them to the model, and let it answer from those passages with a reference to each.
realizes:
- '[[Grounding]]'
aliases:
- Retrieval-Augmented Generation
- RAG
---

# Retrieval from Documents

## Problem

People ask questions whose answer is somewhere in a large pile of documents.

## Context

Handbooks, contracts, manuals and reports: too much to give to the model at once.

## Forces

- Enough text to answer vs. so much that the answer gets lost.

## Solution

Split the documents into passages and make them searchable, by word and by meaning. Give each passage some context, such as the title and the subject, because a passage alone often does not say what it is about. For each question, fetch the best passages and ask the model to answer only from them, with a reference, or to say that the answer is not there. Test the search separately from the answer, so that you know where a mistake comes from.

## Architecture

```text
Documents → passages → search index
Question → search (within the user's rights) → passages + question → model → answer with references
```

## Advantages

- A changed document counts as soon as it is indexed again.
- The reader can open the source.

## Disadvantages

- If the search misses the passage, the answer is wrong or empty.
- Weak at questions about the whole collection, and at counting.

## Risks

- Old and new versions of a document are both found. Keep the date and status with each passage.
- A document can contain hidden instructions to the model.

## When to Use

- The answer is written down in one or a few passages.

## When Not to Use

- Figures and records → [[Questions Turned into Queries]].
- A handful of short documents → [[All Sources in the Prompt]].

## Alternatives

[[Retrieval over a Knowledge Graph]], [[All Sources in the Prompt]].

## Examples

- "How many days of notice does this contract ask for?" The answer quotes the clause and links to it.

## Related Decisions

- [[Select How AI Answers Are Grounded]]
- [[Select Vector Search Placement]]
