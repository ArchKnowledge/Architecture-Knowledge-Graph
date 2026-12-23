---
id: DA-APT-0010
type: anti-pattern
title: Training a Model to Teach It Facts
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
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: quarterly
review_date: 2027-03-22
sources:
  - "Ovadia et al., Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs, 2024 version, https://arxiv.org/abs/2312.05934"
  - "Lewis et al., Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks, 2021 version, https://arxiv.org/abs/2005.11401"
evidence:
  - {type: source-check, ref: "Ovadia et al. 2024, abstract and results", date: 2026-12-23, note: "Grade C, read as a preprint. Supports: fetching passages did consistently better than extra training for adding facts, for three models in 2024. Checked by an AI assistant."}
  - {type: source-check, ref: "Lewis et al. 2021, abstract and introduction", date: 2026-12-23, note: "Grade C, read as a preprint. Supports: what a model learned cannot easily be renewed or traced to a source. Checked by an AI assistant."}
summary: A model gets extra training on company documents so that it knows the facts, after which nobody can update, trace or shield them.
aliases:
- Fine-Tuning for Facts
mitigated-by:
- '[[Retrieval from Documents]]'
---

# Training a Model to Teach It Facts

## Problem

An organisation trains a model on its own documents, and expects it to know what they say.

## Symptoms

- The model gives last year's rule.
- Nobody can say which document an answer comes from.

## Root Causes

- Training is seen as reading. It mostly changes how a model responds.

## Consequences

- Each change in the documents needs new training.
- Facts cannot be taken out one by one, and every user of the model can reach them.

## Detection

Change a rule in a document, and ask the model about it the next day.

## Remediation

Leave the facts in the sources and look them up for each question. Keep extra training for form: tone, fixed formats, the words of a profession.

## Alternative Patterns

[[Retrieval from Documents]], [[Questions Turned into Queries]].

## When It May Be Acceptable

For stable knowledge without confidential parts, together with looking up sources.
