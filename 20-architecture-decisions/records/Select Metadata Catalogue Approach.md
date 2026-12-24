---
id: DA-ADR-0034
type: decision
title: Select Metadata Catalogue Approach
domain: Metadata Management
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources: []
evidence: []
summary: Reusable decision record for choosing how people find out which data exists, what it means and whom to ask.
aliases:
- Data Catalogue Selection
- Metadata Architecture
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Metadata Catalogue Decision Tree]]'
decides:
- '[[Metadata]]'
---

# Select Metadata Catalogue Approach

## Context

People lose time because they cannot find data, or do not know what it means. Decision archetype.

## Problem

How do people find out which data exists, what it means, and whom to ask?

## Options

1. [[Descriptions Beside the Data]]
2. [[Shared List of Data Sets]]
3. [[Data Catalogue]]
4. [[Connected Catalogues]]

The options build on each other. A catalogue works better when the descriptions are kept beside the data.

## Evaluation Criteria

Easy to find for others; stays current; explains the meaning; shows the origin; little to set up.

## Trade-offs

A list by hand is ready in weeks, and shows what people need. A product keeps up with hundreds of tables, but costs money and does not write the explanations. The work of describing remains in every option.

## Decision

Pending — per organisation. The [[Data Architect]] decides, together with the people who search for data.

## Consequences

- Every described data set has a [[Data Owner]].
- Describing data is part of making it; see [[Metadata Is Captured by Design]].

## Assumptions

- The border of about fifty data sets in the tree is this knowledge base's own choice. It is about what one person can keep up by hand.

## Constraints

- Who may see that sensitive data exists.

## Related Architecture

- [[Metadata Management Reference Architecture]]
- [[Select Data Ownership Model]]: who describes and maintains.
- [[Select Build or Buy]]: when you need a product.

## Open Questions

- Not covered: a list of processing of personal data that a law asks for. That has its own contents.
