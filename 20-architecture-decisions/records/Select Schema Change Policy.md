---
id: DA-ADR-0025
type: decision
title: Select Schema Change Policy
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/187", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for how to change the structure or meaning of data that others use, without breaking their work.
aliases:
- Schema Evolution Policy
- API Versioning Policy
- How to Change Shared Data
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Schema Change Decision Tree]]'
decides:
- '[[Compatible Change]]'
---

# Select Schema Change Policy

## Context

Shared data changes all the time: tables, files, messages and interfaces. Each change can break the work of others. A policy says beforehand which changes are free, and what happens with the rest. Decision archetype.

## Problem

How do we change shared data, so that users can go on and old forms do not stay for ever?

## Options

1. [[Compatible Changes Only]]
2. [[Coordinated Change]]
3. [[Parallel Change]]
4. [[Versions Side by Side]]

Goes with all of them: [[Tolerant Reader]].

## Evaluation Criteria

Whether users have to act; how long old forms stay; work for the owner; how clean the structure stays; whether it works with unknown users.

## Trade-offs

What saves the users work costs the owner work, and the other way round. Compatible changes cost both sides the least, but they cannot repair a wrong structure.

## Decision

Pending — per context. A workable policy often combines the options: compatible changes are free, and each breaking change follows the tree.

## Consequences

- Somebody records who uses the data.
- Each form that will disappear has an end date and an owner.
- A change in meaning counts as a breaking change, also when the structure stays the same. An automatic check does not see it. Give the field a new name, so that nobody uses the new values with the old meaning.

## Assumptions

- It is clear who owns the data and may decide on changes; see [[Select Data Ownership Model]].

## Constraints

- Agreements with users, such as a period of notice in a contract.
- Data that is kept in the old form, such as events, has to stay readable.

## Related Architecture

- [[Data Contract]]: the place to write down the policy for one set of data.
- [[Select Interaction Style Between Systems]]
