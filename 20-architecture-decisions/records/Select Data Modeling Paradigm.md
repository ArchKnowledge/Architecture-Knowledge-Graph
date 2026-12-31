---
id: DA-ADR-0016
type: decision
title: Select Data Modeling Paradigm
domain: Data Modeling
layer:
- logical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-23
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/278", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Reusable decision record for choosing between a normalised, dimensional, Data Vault, document or graph model, or one wide table, per layer of a platform.
aliases:
- Data Vault or Star Schema
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Data Modeling Paradigm Decision Tree]]'
depends-on:
- '[[Meaning Before Representation]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Data Modeling Paradigm

## Context

A logical model is needed for a system or for one layer of a data platform. Decision archetype.

## Problem

Which structure fits the questions that are asked and the way the data changes?

This is about the form in which the data is stored. An ER diagram is not in the list, because it is a way to find out and draw what the data is, before you choose a form; see [[Entity-Relationship Modeling]] and [[Select Data Modeling Method]].

## Options

1. [[Normalised Model]]
2. [[Dimensional Model]]
3. [[Data Vault]]
4. [[Document Model]]
5. [[Property Graph Model]]
6. [[Wide Table]], for one report or analysis

## Evaluation Criteria

Main questions; who changes the data; number of sources and how often they change; need to show what a source delivered; skills.

## Trade-offs

Storing each fact once keeps changes safe but makes reading harder. Models for reading repeat data. Data Vault makes adding sources easier and needs a second model for users. It also takes people and tools that can maintain it. Without those, keep each delivery as it was received, and put a dimensional model on top: see [[Layered Data Refinement]].

## Decision

Pending — per context. Decide per system or per layer, not once for the whole organisation.

## Consequences

The choice decides which history patterns fit:

| Paradigm | How history is usually kept |
|---|---|
| Normalised | [[System-Versioned History Table]] or [[Bitemporal Data Model]] |
| Dimensional | [[Slowly Changing Dimension Type 2]] |
| Data Vault | Built in: satellites keep each delivery by load date. Backdated corrections still need the date on which something was true. |
| Document or graph | Depends on the product. Check it before choosing. |

Common combinations: normalised systems that feed dimensional marts, and a Data Vault with dimensional marts on top. A conflict to avoid: a Data Vault that users query directly.

## Assumptions

- The meaning of the data is agreed first, in an [[Information Model]].

## Constraints

- Products and skills that are already in place.

## Related Architecture

- [[Select Data Store]]: the kind of database that keeps the model is a separate choice.
- [[Governed Analytical Data Platform]]
- [[Layered Data Refinement]]
