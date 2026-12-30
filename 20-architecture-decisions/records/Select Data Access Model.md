---
id: DA-ADR-0013
type: decision
title: Select Data Access Model
domain: Data Security & Privacy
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
created: 2026-12-23
updated: 2026-12-30
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/185", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing between access by role, by attributes and by relationship for a data set or platform.
decision_status: proposed
decided-by:
- '[[Security Architect]]'
supported-by:
- '[[Data Access Model Decision Tree]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Data Access Model

## Context

Several groups of people will use a data set or platform, and not everyone may see everything. Decision archetype.

## Problem

How do we decide who may see which data, in a way that is precise enough and can still be explained?

## Options

1. [[Role-Based Access Control]]
2. [[Role-Based Access Control]] with a few rules on records
3. [[Attribute-Based Access Control]] on top of roles
4. [[Relationship-Based Access Control]] on top of roles, when the link between a person and a record decides

Goes with rules per record: [[Emergency Access]], where refusing access can harm people.

## Evaluation Criteria

Precision; ease of explaining and reviewing; quality of the properties of users and data; number of combinations; support in the platform.

## Trade-offs

Roles are easy to review but coarse. Attributes are precise, but depend on correct properties and are harder to review.

## Decision

Pending — per context. The [[Security Architect]] decides together with the [[Data Owner]].

## Consequences

Access by attributes makes the quality of classification and user data a security matter. Access by role needs a regular review of who has which role.

## Assumptions

- Data sets have an owner who decides who may have access.

## Constraints

- Law and contracts, such as the [[GDPR]] for personal data.
- What the platform and its tools can enforce.

## Related Architecture

- [[Governed Analytical Data Platform]]
