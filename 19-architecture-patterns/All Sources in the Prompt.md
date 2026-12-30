---
id: DA-PAT-0043
type: pattern
title: All Sources in the Prompt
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
  - "Liu et al., Lost in the Middle: How Language Models Use Long Contexts, 2023 version, https://arxiv.org/abs/2307.03172"
  - "Hong et al. (Chroma), Context Rot: How Increasing Input Tokens Impacts LLM Performance, 2025, https://research.trychroma.com/context-rot"
  - "OpenAI, Prompt caching, https://platform.openai.com/docs/guides/prompt-caching"
evidence:
  - {type: source-check, ref: "Liu et al. 2023, Lost in the Middle, abstract", date: 2026-12-23, note: "Grade C, read as a preprint. Supports: in 2023, models used information in the middle of a long text less well than at the start or the end. Newer models were not tested. Checked by an AI assistant."}
  - {type: source-check, ref: "Hong et al. 2025, Context Rot", date: 2026-12-30, note: "Grade C, a supplier of search software. Supports: 18 models, among them the newest at that time, became less reliable with longer texts, also on simple tasks. Checked by an AI assistant."}
  - {type: source-check, ref: "OpenAI, Prompt caching", date: 2026-12-30, note: "Grade A for this product. Supports: text at the start of a prompt that was sent before costs less and is processed faster. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/215", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Give the model the complete set of sources with every question, without a search step.
realizes:
- '[[Grounding]]'
aliases:
- Long-Context Prompting
no_example_product: It uses a function of software that you already have.
---

# All Sources in the Prompt

## Problem

A search step takes work to build, and it can miss the right passage.

## Context

A small set of sources that all belong together, such as one handbook.

## Forces

- Simple vs. the cost and time of sending everything each time.

## Solution

Put all sources in the prompt, each with its name and date, and ask for an answer with a reference. Measure how good the answers are when the answer stands in the middle.

## Architecture

```text
All sources + question → model → answer with references
```

## Advantages

- Nothing to build, and nothing is missed by a search.

## Disadvantages

- Every question sends everything, which takes time and money. Many suppliers charge less for text that is sent again.
- Stops working when the set grows.

## Risks

- The model overlooks something in a long text. In 2025 this still held for 18 models: the longer the text, the less reliable they were.

## When to Use

- The sources fit easily, change little, and every user may see all of them.

## When Not to Use

- The set grows, or users have different rights → [[Retrieval from Documents]].

## Alternatives

[[Retrieval from Documents]].

## Examples

- An assistant for one product, with a manual of forty pages.

## Related Decisions

- [[Select How AI Answers Are Grounded]]
