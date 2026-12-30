---
id: DA-STD-0011
type: standard
title: SHACL
domain: Standards & Regulations
status: proposed
quality: draft
confidence: high
epistemic_status: external-standard
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-30
updated: 2026-12-30
sources:
  - "W3C, Shapes Constraint Language (SHACL), Recommendation of 20 July 2017, https://www.w3.org/TR/shacl/"
  - "W3C, OWL 2 Web Ontology Language Primer (Second Edition), Recommendation of 11 December 2012, https://www.w3.org/TR/owl2-primer/"
evidence:
  - {type: source-check, ref: "W3C, SHACL, abstract", date: 2026-12-30, note: "Grade A. Supports: a language for validating RDF graphs against a set of conditions, which are written as shapes in RDF themselves. Checked by an AI assistant."}
  - {type: source-check, ref: "OWL 2 Primer, section 2 on what OWL 2 is not", date: 2026-12-30, note: "Grade A. Supports: OWL 2 cannot enforce that a piece of information is present, and a fact that is missing counts as unknown, not as false. Checked by an AI assistant."}
summary: Shapes Constraint Language - a W3C language for checking whether data in RDF follows a set of rules.
aliases:
- Shapes Constraint Language
issuing_organization: W3C
standard_version: SHACL (W3C Recommendation)
standard_date: 2017-07-20
depends-on:
- '[[RDF 1.1]]'
---

# SHACL

## Scope

Checking whether data in RDF is complete and follows the rules, for example that every order has exactly one customer.

## Requirements

Rules are written as shapes (paraphrased): which things a shape is about, which properties they must have, how many, and which values are allowed. A check gives a report with the violations.

## Applicability

Data in RDF, such as a knowledge graph or a published vocabulary. It does not fit data in ordinary tables: use the constraints of the database, or data quality rules.

SHACL checks what is there. [[OWL 2]] derives new facts, and treats a missing fact as unknown instead of wrong. They can be used together.

## Related Architecture Concepts

[[Ontology]], [[Semantic Model]].

## Verification Notes

The abstract and the date were read in the specification. Version 1.2 was a draft in December 2026.
