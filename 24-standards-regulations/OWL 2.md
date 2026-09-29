---
id: DA-STD-0002
type: standard
title: OWL 2
domain: Standards & Regulations
status: proposed
quality: draft
confidence: high
epistemic_status: external-standard
publication_tier: community
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources:
- OWL 2 Web Ontology Language Document Overview (Second Edition), W3C Recommendation, https://www.w3.org/TR/owl2-overview/
evidence: []
summary: Web Ontology Language 2 — a W3C language for ontologies with formally defined semantics, enabling reasoning over classes, properties and individuals.
aliases:
- Web Ontology Language
issuing_organization: W3C
standard_version: OWL 2 (Second Edition)
standard_date: 2012-12-11
depends-on:
- '[[RDF 1.1]]'
---

# OWL 2

## Scope

Formal ontologies: classes, object and data properties, individuals, axioms (subclass, equivalence, disjointness, cardinality restrictions), with profiles (EL, QL, RL) trading expressiveness for reasoning performance.

## Requirements

Not a compliance standard; defines language syntax and semantics. OWL semantics are open-world: absence of a statement does not imply its negation.

## Applicability

Domain ontologies requiring inference or consistency checking; semantic integration.

## Related Architecture Concepts

[[Ontology]], [[Semantic Model]].

## Related Controls

[[Model Validation Control]] (ontology consistency checks).

## Verification Notes

OWL 2 first became a Recommendation in 2009; the Second Edition date is from the author's knowledge; verify before approval.
