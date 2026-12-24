---
id: DA-ADR-0039
type: decision
title: Select Cloud or Own Data Centre
domain: Data Platforms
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
summary: Reusable decision record for choosing where one application runs, in a public cloud, at a hosting partner, in an own data centre, or divided.
aliases:
- Cloud or On-Premises
- Hosting Decision
decision_status: proposed
decided-by:
- '[[Platform Architect]]'
supported-by:
- '[[Hosting Decision Tree]]'
decides:
- '[[Data Platform]]'
---

# Select Cloud or Own Data Centre

## Context

An application is new, or its equipment or contract ends. Where should it run? Decision archetype, for one application at a time. General advice helps less here than with other decisions: contracts, people and costs of the organisation weigh most.

## Problem

Who runs the equipment, and where?

## Options

1. [[Public Cloud with Managed Services]]
2. [[Servers Run by a Hosting Partner]]
3. [[Own Data Centre]]
4. [[Cloud and Own Data Centre Together]]

Not an option: [[Moved to the Cloud Unchanged]].

## Evaluation Criteria

Grows and shrinks with the load; little work; low costs at a steady load; short distance and control; easy to leave.

## Trade-offs

A cloud sells flexibility. Who needs it gets good value, and who has a steady and heavy load may pay for something they do not use. An own data centre is only cheaper when the people are there anyway.

## Decision

Pending — per application. Calculate over five years, and include people, equipment, moving, and leaving again. The [[Platform Architect]] decides, with the people responsible for money and security.

## Consequences

- In every option, rights, data and settings remain your own responsibility.
- Write down for each supplier how you would leave.

## Assumptions

- A ready-made service that does the whole task was considered first; see [[Select Build or Buy]].

## Constraints

- Laws and contracts about where data may be, and which countries can demand access.
- Policy of your own organisation or government. In some, the public cloud is the rule, and another choice has to be explained.

## Related Architecture

- [[Select Encryption Key Management]]: who can read the data.
- [[Select Data Migration Approach]]: how to move.

## Open Questions

- The sources disagree. The British government advises its organisations to use the public cloud unless that is impossible. One software company left it because of the costs. Both can be right for their own situation; independent research on costs has not been looked up yet.
- Personal data at a supplier from outside the EU is a legal question, which this record does not answer.
