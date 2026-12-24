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
version: 0.1.1
created: 2026-12-23
updated: 2026-12-24
review_cycle: annual
review_date: 2027-04-26
sources: []
evidence: []
summary: Reusable decision record for choosing between a normalised, dimensional, Data Vault, document or graph model, per layer of a platform.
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

## Options

1. [[Normalised Model]]
2. [[Dimensional Model]]
3. [[Data Vault]]
4. [[Document Model]]
5. [[Property Graph Model]]

## Evaluation Criteria

Main questions; who changes the data; number of sources and how often they change; need to show what a source delivered; skills.

## Trade-offs

Storing each fact once keeps changes safe but makes reading harder. Models for reading repeat data. Data Vault makes adding sources easier and needs a second model for users.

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
