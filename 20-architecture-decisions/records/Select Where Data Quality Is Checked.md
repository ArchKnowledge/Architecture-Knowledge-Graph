---
id: DA-ADR-0026
type: decision
title: Select Where Data Quality Is Checked
domain: Data Quality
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
review_cycle: annual
review_date: 2027-11-01
sources: []
evidence: []
summary: Reusable decision record for choosing at which point data is checked, and what happens when a check fails.
aliases:
- Data Validation Strategy
- Where to Validate Data
decision_status: proposed
decided-by:
- '[[Data Architect]]'
supported-by:
- '[[Data Quality Check Decision Tree]]'
decides:
- '[[Data Quality]]'
---

# Select Where Data Quality Is Checked

## Context

Data passes several points between the person who enters it and the person who uses it. A check can be placed at each of them. Early checks prevent mistakes, late checks only find them. Decision archetype.

## Problem

At which point do we check a certain rule, and what happens to data that fails?

## Options

1. [[Check at Entry]]
2. [[Data Quality Gate]], which sets single records aside on the way
3. [[Check Before Publishing]], which holds back a whole load
4. [[Data Quality Monitoring]], which lets data through and warns

## Evaluation Criteria

How early a mistake is found; whether wrong data reaches users; whether the work goes on; what kinds of mistakes it finds; effort.

## Trade-offs

Stopping data protects the users, but they wait. Letting it through keeps the work going, but somebody may use wrong data. Checking at the entry avoids this choice, but is not always possible.

## Decision

Pending — per context. Decide per rule, and start with the few rules whose violation does the most harm.

## Consequences

- Each rule has an owner, and each failed check goes to a person.
- Records that are set aside need somebody who repairs them and a date by which that is done.

## Assumptions

- The rules are written down; see [[Data Quality Rule Specification]].

## Constraints

- Systems and suppliers that you cannot change.

## Related Architecture

- [[Quality Is Managed at the Source]]
- [[Data Contract]]: agreements with the supplier of the data about its quality.
