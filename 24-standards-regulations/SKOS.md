---
id: DA-STD-0001
type: standard
title: SKOS
domain: Standards & Regulations
status: proposed
quality: draft
confidence: high
epistemic_status: external-standard
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-01
sources:
  - "W3C, SKOS Simple Knowledge Organization System Reference, Recommendation of 18 August 2009, https://www.w3.org/TR/skos-reference/"
evidence:
  - {type: source-check, ref: "SKOS Reference, status, sections 1, 5.4 and 10", date: 2026-12-23, note: "Grade A. Supports: the date, the scope, one prefLabel per language, and the mapping relations. Checked by an AI assistant."}
summary: Simple Knowledge Organization System — a W3C data model for representing thesauri, taxonomies, classification schemes and other controlled vocabularies in RDF.
aliases:
- Simple Knowledge Organization System
issuing_organization: W3C
standard_version: SKOS Reference (W3C Recommendation)
standard_date: 2009-08-18
depends-on:
- '[[RDF 1.1]]'
---

# SKOS

## Scope

Representation of knowledge organization systems (thesauri, taxonomies, classification schemes, subject heading lists) as RDF data.

## Requirements

Key constructs (paraphrased): `skos:Concept`, `skos:ConceptScheme`, labels (`prefLabel`, `altLabel`, `hiddenLabel`), documentation (`definition`, `scopeNote`), semantic relations (`broader`, `narrower`, `related`), and mapping relations across schemes (`exactMatch`, `closeMatch`, `broadMatch`, `narrowMatch`, `relatedMatch`). Integrity conditions include at most one `prefLabel` per language per concept.

## Applicability

Business glossaries, taxonomies, code-list semantics ([[Reference Data]]), mapping between vocabularies.

## Related Architecture Concepts

[[Taxonomy]], [[Controlled Vocabulary]], [[Semantic Model]], [[Business Concept]].

## Related Controls

[[Naming Standard Control]] (preferred labels).

## Verification Notes

The date, the scope and the rule for `prefLabel` were read in the specification. W3C publishes errata separately; they were not read.
