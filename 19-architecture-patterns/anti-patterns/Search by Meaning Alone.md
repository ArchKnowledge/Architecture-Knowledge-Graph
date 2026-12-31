---
id: DA-APT-0024
type: anti-pattern
title: Search by Meaning Alone
domain: Data Platforms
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
  - "Microsoft, Hybrid search, https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview"
  - "Thakur et al., BEIR: A Heterogeneous Benchmark for Zero-shot Evaluation of Information Retrieval Models, NeurIPS 2021, https://arxiv.org/abs/2104.08663"
evidence:
  - {type: source-check, ref: "Microsoft, Why use hybrid search", date: 2026-12-24, note: "Grade A for this product. Supports: words do better for product codes, special terms, dates and names. Checked by an AI assistant."}
  - {type: source-check, ref: "BEIR, abstract", date: 2026-12-24, note: "Grade B, scientific research; only the abstract was read. Supports: on 18 collections, plain search on words was a strong starting point, and models for meaning often did worse on subjects that they were not trained for. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Hybrid search, on several languages", date: 2026-12-31, note: "Grade A for this product. Supports: with a model for several languages, search by meaning finds texts in another language without translation. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Search by meaning replaces search by words, without a test, because it is newer.
aliases:
- Vector-Only Search
mitigated-by:
- '[[Vectors in the Search Index]]'
---

# Search by Meaning Alone

## Problem

People type an exact number or name, and get ten things that are "about the same".

## Symptoms

- The right document exists, but its code does not find it.
- Something always appears, also for a question that has no answer here.
- Nobody can say why a result is in the list.

## Root Causes

- The examples on the internet start with vectors.
- There is no list of real questions with the right answers.

## Consequences

- People lose trust in the search, or an AI assistant answers from the wrong text.

## Detection

- Search for ten codes, names and dates that you know.
- Compare with plain search on words, on fifty real questions.

## Remediation

- Put search by words back beside it; see [[Vectors in the Search Index]].
- Leave out results that are not similar enough, so that the search can say that there is nothing.

## Alternative Patterns

[[Vectors in the Search Index]]; [[Search Index]].

## When It May Be Acceptable

For pictures or sound, which have no words to search on. Also when people search in another language than the texts, if codes and names do not matter and a test with real questions shows that it works.
