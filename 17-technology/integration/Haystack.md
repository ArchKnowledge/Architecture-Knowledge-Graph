---
id: DA-TEC-0031
type: technology
title: Haystack
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Haystack documentation, Introduction and Retrievers, https://docs.haystack.deepset.ai/docs/intro"
evidence:
  - {type: source-check, ref: "Haystack, Introduction and Retrievers", date: 2026-12-24, note: "Grade A for the product itself. Supports: building applications that look up documents for a language model, from parts that each do one step. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source framework for applications that let a language model answer from your documents.
vendor: deepset (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Retrieval from Documents]]'
---

# Haystack

## Purpose

Build the steps between a question, your documents and an answer.

## Capabilities

- Selects the documents that fit a question.
- Joins steps to a pipeline, with parts that you can replace.

## Limitations

- Good answers depend on the documents and the search, and not on the framework.
- Whether a user may see a document is for you to arrange; see [[Answers Within User Rights]].

## Architecture Role

Application between the user, a search store and a language model.

## Applicable Patterns

[[Retrieval from Documents]]

## Alternatives

Your own code for the few steps that you need.

## Integration

Works with several stores for vectors and text.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
