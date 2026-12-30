---
id: DA-PAT-0014
type: pattern
title: Concept-to-Model Traceability
domain: Semantic Architecture
layer:
- semantic
- information
- logical
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "W3C, Semantic Annotations for WSDL and XML Schema (SAWSDL), Recommendation of 28 August 2007, https://www.w3.org/TR/sawsdl/"
  - "W3C, Metadata Vocabulary for Tabular Data, Recommendation of 17 December 2015, https://www.w3.org/TR/tabular-metadata/"
evidence:
  - {type: source-check, ref: "SAWSDL, the modelReference attribute", date: 2026-12-23, note: "Grade A for the mechanism. Supports: a schema element can carry links to concepts in a semantic model. Only for XML Schema and WSDL, and only the link to the concept, not the chain through information, logical and physical models. Checked by an AI assistant."}
  - {type: source-check, ref: "W3C, Metadata Vocabulary for Tabular Data, propertyUrl", date: 2026-12-30, note: "Grade A for the mechanism. Supports: the description of a column can hold the web address of a term. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/217", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Link every model element at each layer to the governed concept it represents and to the model element it realizes, so meaning and impact can be traced across layers.
realizes:
- '[[Meaning Before Representation]]'
mitigates:
- '[[Implicit Semantics]]'
- '[[Overloaded Attribute]]'
supported-by:
- '[[Traceability Control]]'
no_example_product: It is a way to design your data or software, and works with any product.
---

# Concept-to-Model Traceability

## Problem

Nobody can tell which business concept a table or column represents, or which models are affected when a definition changes.

## Context

Organisations with governed business concepts and models at multiple layers.

## Forces

- Traceability value vs. maintenance effort.

## Solution

Maintain explicit links: `physical column → realizes → logical attribute → realizes → information attribute → represents → concept`. Store the links as metadata (e.g. concept IRIs in model annotations) and validate them automatically. For files with ordinary tables there is a standard: with CSV on the Web, a column can point to a term. Start with the most important data, because linking everything rarely gets finished.

## Architecture

```text
Concept (semantic) ◀─represents─ Information element ◀─realizes─ Logical element ◀─realizes─ Physical element
```

## Advantages

- Impact analysis of definition changes; shared meaning in integration and migration.

## Disadvantages

- Needs tooling and discipline.

## Risks

- Links created mechanically without semantic review.

## When to Use

- Governed, shared or regulated data.

## When Not to Use

- Throw-away prototypes.

## Alternatives

Glossary-only linking (catalog term to column) — weaker, skips intermediate layers.

## Examples

- Column `klant.ingangsdatum` linked to concept "Customer Since Date" through the information model.

## Related Decisions

- [[Select Semantic Modeling Formalism]]
