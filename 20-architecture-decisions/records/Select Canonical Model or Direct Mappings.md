---
id: DA-ADR-0031
type: decision
title: Select Canonical Model or Direct Mappings
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources: []
evidence: []
summary: Reusable decision record for choosing the format in which systems exchange data — translated directly, published by the source, a shared model or a standard of the industry.
aliases:
- Exchange Format Strategy
- Canonical Data Model Decision
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Exchange Model Decision Tree]]'
decides:
- '[[Data Integration]]'
---

# Select Canonical Model or Direct Mappings

## Context

Systems that exchange data rarely use the same format. Somebody has to translate, and the question is where, and into what. Decision archetype.

## Problem

In which format do systems exchange data, and who decides what it looks like?

## Options

1. [[Direct Mapping]]
2. [[Published Source Format]]
3. [[Shared Exchange Model]]
4. [[Adopted Industry Exchange Model]]

When the format of the other side would bring a strange structure into your own system, [[Translation Layer at the Border]] is added.

## Evaluation Criteria

Number of translations; how much has to be agreed; how easily one system changes; understood by other organisations; how quickly the first connection works.

## Trade-offs

A shared model saves translations, but costs agreement. It pays off from about four systems that all send and receive. Below that, it adds work. A published format of the source needs the least agreement, but leaves the translation to each receiver.

## Decision

Pending — per subject, not once for the whole organisation. Orders can have a shared model, while the staff list is published by its source.

## Consequences

- Each format has an owner, a description and a rule for changes; see [[Data Contract]] and [[Select Schema Change Policy]].
- Translations are kept where people can find them.

## Assumptions

- It is known which system is the source of the data; see [[Each Data Element Has an Authoritative Source]].

## Constraints

- Formats that a law or a partner prescribes.
- Bought software with a fixed format.

## Related Architecture

- [[Bounded Context]]
- [[Select Data Integration Style]]: how the data travels, instead of what it looks like.
- [[Select Reference Data Management Style]]: the same question for lists of codes.

## Open Questions

- Experts disagree about shared models. Hohpe and Woolf recommend one when the number of systems grows. Tilkov (2015) advises against it, unless it stays small and teams are free to use it. This decision takes a middle course: small models per subject. Do reviewers agree?
