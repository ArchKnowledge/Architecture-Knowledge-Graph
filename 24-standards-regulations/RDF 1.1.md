---
id: DA-STD-0003
type: standard
title: RDF 1.1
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
updated: 2026-12-31
sources:
  - "W3C, RDF 1.1 Concepts and Abstract Syntax, Recommendation of 25 February 2014, https://www.w3.org/TR/rdf11-concepts/"
  - "W3C, RDF 1.2 Concepts and Abstract Data Model, Candidate Recommendation Draft of 16 November 2026, https://www.w3.org/TR/rdf12-concepts/"
evidence:
  - {type: source-check, ref: "RDF 1.1 Concepts, status and introduction", date: 2026-12-23, note: "Grade A. Supports: the date, triples, IRIs, literals, blank nodes and datasets. Checked by an AI assistant."}
  - {type: source-check, ref: "RDF 1.2 Concepts, status and introduction", date: 2026-12-23, note: "Grade A for its own status on 16 November 2026. Supports: RDF 1.2 is an update that is not final yet, and adds triple terms. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/262", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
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

RDF 1.1 is the current Recommendation. Its successor, RDF 1.2, was a Candidate Recommendation Draft on 16 November 2026. It lets a triple be part of another triple. Look again at the next review.
