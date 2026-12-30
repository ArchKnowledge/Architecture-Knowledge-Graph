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
version: 0.2.1
created: 2026-12-24
updated: 2026-12-24
sources:
  - "GDPR, article 30 Records of processing activities, https://gdpr-info.eu/art-30-gdpr/"
evidence:
  - {type: source-check, ref: "GDPR, article 30(1) and 30(5)", date: 2026-12-30, note: "Grade A for the text of the law, read on a site that copies it. Supports: the contents of the register, and an exemption under 250 employees that has exceptions. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/189", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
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
- The [[GDPR]] asks many organisations for a register of what they do with personal data: why, about whom, which kinds of data, and who receives it. Keep that register separate, because it describes activities and not data sets. Link each activity to its data sets in the catalogue, so that nobody describes the same data twice.

## Related Architecture

- [[Metadata Management Reference Architecture]]
- [[Select Glossary, Dictionary or Catalogue]]: whether you need a catalogue at all, or first a glossary or a dictionary.
- [[Select Data Ownership Model]]: who describes and maintains.
- [[Select Build or Buy]]: when you need a product.

## Open Questions

- Not covered: which organisations are exempt from the register of personal data processing. The exemption for fewer than 250 employees has exceptions. Ask the [[Privacy Specialist]].
