---
id: DA-CON-0014
type: concept
title: Taxonomy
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
definition: A hierarchical classification of concepts organised by broader/narrower relationships.
specializes:
- '[[Semantic Model]]'
depends-on:
- '[[Controlled Vocabulary]]'
supported-by:
- '[[SKOS]]'
---

# Taxonomy

## Definition

A Taxonomy is a hierarchical classification of concepts organised by broader/narrower relationships.

## Explanation

Taxonomies support classification, navigation and aggregation (e.g. product categories, document types). In [[SKOS]], a taxonomy is a concept scheme with `skos:broader`/`skos:narrower` relations. Many [[Reference Data|reference data]] sets are taxonomies.

## Distinctions

- Broader/narrower in a taxonomy is **not necessarily** class specialization ("is-a"): it may mean part-of or topical grouping. Ontologies make that distinction explicit.
- Versus [[Controlled Vocabulary]]: a flat list without hierarchy.

## Examples

- Product category hierarchy: Insurance → Non-life → Motor → Motor third-party liability.
