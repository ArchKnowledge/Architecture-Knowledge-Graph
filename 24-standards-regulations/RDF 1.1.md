---
id: DA-STD-0003
type: standard
title: RDF 1.1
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
- RDF 1.1 Concepts and Abstract Syntax, W3C Recommendation, https://www.w3.org/TR/rdf11-concepts/
evidence: []
summary: Resource Description Framework 1.1 — the W3C graph data model of subject–predicate–object triples identified by IRIs, underlying SKOS and OWL.
aliases:
- Resource Description Framework
- RDF
issuing_organization: W3C
standard_version: RDF 1.1 Concepts and Abstract Syntax
standard_date: 2014-02-25
---

# RDF 1.1

## Scope

Abstract graph data model (triples, IRIs, literals, blank nodes, datasets) and serializations (e.g. Turtle, N-Triples, JSON-LD, RDF/XML).

## Requirements

Data model definition; not a compliance standard.

## Applicability

Semantic models, linked data, knowledge graph exports. This repository's `dakb.py export` emits Turtle as a transformation path.

## Related Architecture Concepts

[[Ontology]], [[Semantic Model]], [[Metadata]].

## Related Controls

None.

## Verification Notes

A successor (RDF 1.2) was in progress at W3C at the time of writing; status to be checked by the reviewer.
