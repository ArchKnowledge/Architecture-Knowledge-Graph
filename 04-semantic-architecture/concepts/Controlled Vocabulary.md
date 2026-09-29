---
id: DA-CON-0015
type: concept
title: Controlled Vocabulary
domain: Semantic Architecture
layer:
- semantic
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
maturity: 2
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
definition: A governed list of approved terms, each with a defined meaning, used to label and classify information consistently.
specializes:
- '[[Semantic Model]]'
governed-by:
- '[[Terminology Governance]]'
supported-by:
- '[[SKOS]]'
---

# Controlled Vocabulary

## Definition

A Controlled Vocabulary is a governed list of approved terms, each with a defined meaning, used to label and classify information consistently.

## Explanation

It is the simplest form of [[Semantic Model]]. Its key properties are: preferred terms, definitions, synonyms mapped to preferred terms, forbidden terms, and a change process. This knowledge base itself uses a controlled vocabulary (`00-system/terminology/terminology.yaml`), governed by [[Terminology Governance]].

## Distinctions

- Versus [[Reference Data]]: reference data are the *coded values* used in data (e.g. `NL`, `DE`); a controlled vocabulary governs *terms and meanings*. A code list is often the data realization of a controlled vocabulary.
- Versus [[Taxonomy]]: no hierarchy required.

## Examples

- The list of approved document types in a records management system.
