---
id: DA-ADR-0030
type: decision
title: Select Reference Data Management Style
domain: Reference Data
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
version: 0.2.1
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing who keeps a shared list of codes, and how it reaches the systems — inside one application, from a standard, as a published list or from a hub.
aliases:
- Code List Management
- Reference Data Strategy
decision_status: proposed
decided-by:
- '[[Data Owner]]'
supported-by:
- '[[Reference Data Management Decision Tree]]'
decides:
- '[[Reference Data]]'
---

# Select Reference Data Management Style

## Context

Lists of codes, such as countries, currencies, departments and statuses, are in almost every system. When each system has its own version, data no longer fits together. Decision archetype.

## Problem

Who manages each code list and decides what is on it, and how do all systems get the same version? Does that need a special system?

## Options

1. [[Code List Inside One Application]]
2. [[Adopted Standard Code List]]
3. [[Published Code List]]
4. [[Reference Data Hub]]

When a system cannot take over the codes, [[Code List Mapping]] is added. A standard list can also reach the systems through a hub, when there are too many lists or changes to do by hand.

## Evaluation Criteria

Same codes everywhere; own say in the content; fits with the outside world; how quickly a change arrives; how much work it is.

## Trade-offs

A standard saves work and fits with others, but you do not decide what is on it. A published list is ready quickly, but copies can be behind. A hub shows who has which version, but is one more system to look after.

## Decision

Pending — per list. An organisation can use a standard for countries, a published list for departments, and values inside one application for its screens.

## Consequences

- Each shared list has a [[Data Owner]], also when it comes from outside.
- Codes are not deleted; see [[Retired Code]].
- New systems have to use the shared lists.

## Assumptions

- The meaning of each code is written down; see [[Controlled Vocabulary]].

## Constraints

- Lists that a law or an authority prescribes.
- Bought software with fixed codes.

## Related Architecture

- [[Reference Data]] and [[Retired Code]]
- [[Select Master Data Hub Style]]: for customers, products and suppliers instead of codes.

## Open Questions

- The options mix two questions: who decides on the content, and how the list is distributed. Should these become two decisions?
