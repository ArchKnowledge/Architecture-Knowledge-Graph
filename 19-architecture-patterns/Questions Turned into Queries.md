---
id: DA-PAT-0042
type: pattern
title: Questions Turned into Queries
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
  - "Sequeda et al., A Benchmark to Understand the Role of Knowledge Graphs on LLM Accuracy for Question Answering on Enterprise SQL Databases, 2023, https://arxiv.org/abs/2311.07509"
evidence:
  - {type: source-check, ref: "Sequeda et al. 2023, abstract", date: 2026-12-23, note: "Grade C, technical report by a supplier of knowledge graph software. Supports: on one insurance schema in 2023, a model wrote correct queries for 16% of the questions, and for 54% when it could use a description of the meaning. Checked by an AI assistant."}
summary: Let the model turn the question into a query on governed data, run it, and show the result together with the query.
realizes:
- '[[Grounding]]'
depends-on:
- '[[Business Concept]]'
aliases:
- Text-to-SQL
- Natural Language to Query
---

# Questions Turned into Queries

## Problem

People ask for figures and records: revenue per region, open orders of a customer. Text search cannot count or add up.

## Context

The answer is in tables.

## Forces

- Free questions vs. figures that must be right.

## Solution

Give the model a description of the data: what tables and fields mean, and which metrics are defined. It writes a query, the database calculates, and the user sees the result and how it was reached. Prefer defined metrics ([[Semantic Layer]]) over free queries on tables. Allow reading only.

## Architecture

```text
Question + description of the data → model → query → database (rights of the user) → result + query shown
```

## Advantages

- The database does the sums, not the model.
- Always current.

## Disadvantages

- Depends on good descriptions. Without them, many queries are wrong.

## Risks

- A wrong query gives a neat-looking number. Test with questions whose answers are known.
- Heavy queries slow down a system that others need.

## When to Use

- Questions about figures, or about the status of single records.

## When Not to Use

- The answer is in text → [[Retrieval from Documents]].

## Alternatives

A normal report, if the same question comes back every week.

## Examples

- "Net revenue in the north last quarter?" The model asks the semantic layer for the metric "net revenue", grouped by region.

## Related Decisions

- [[Select How AI Answers Are Grounded]]
