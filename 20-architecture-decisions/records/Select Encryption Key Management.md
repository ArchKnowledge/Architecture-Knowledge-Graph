---
id: DA-ADR-0036
type: decision
title: Select Encryption Key Management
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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources: []
evidence: []
summary: Reusable decision record for choosing who looks after the keys with which stored data is encrypted.
aliases:
- Encryption Key Strategy
- Customer-Managed or Platform Keys
decision_status: proposed
decided-by:
- '[[Security Architect]]'
supported-by:
- '[[Encryption Key Management Decision Tree]]'
decides:
- '[[Data Protection by Design]]'
---

# Select Encryption Key Management

## Context

Stored data is encrypted. Who has the key decides who can read the data, and who can lose it. Decision archetype, per kind of data.

## Problem

Who makes, keeps and blocks the keys?

## Options

1. [[Keys Managed by the Platform]]
2. [[Own Keys in the Key Service]]
3. [[Keys Kept Outside the Platform]]
4. [[Encryption Before Storing]]

Option 1 is the minimum for all data. Choose one of the others only for the data that needs it. Not an option: [[Key Stored Beside the Data]].

## Evaluation Criteria

The supplier cannot read the data; you can block access; small chance of losing the key; functions of the store keep working; little work.

## Trade-offs

More control means more ways to lock yourself out. In options 1 to 3 the platform handles readable data while it works. Only option 4 prevents that, and then the store can no longer search the field.

## Decision

Pending — per kind of data. The [[Security Architect]] decides, with the [[Data Owner]] and, for personal data, the [[Privacy Specialist]].

## Consequences

- For options 2 to 4, somebody looks after the keys: rights, a log, replacing them, and practising a loss.
- Access rights stay necessary in every option; see [[Select Data Access Model]].

## Assumptions

- Data on its way is also encrypted. That does not depend on this choice.

## Constraints

- Laws and contracts can prescribe where keys are, how strong they are, or which equipment is used.

## Related Architecture

- [[Select Personal Data Protection Technique]]: first see whether you need the data in readable form at all.
- [[Crypto-Shredding]]: deleting data by destroying its key.

## Open Questions

- Does a certain option meet the rules for sending personal data outside the EU? That is a legal question, which this record does not answer.
- Not covered: methods that calculate with encrypted data, and equipment that also shields data during the work.
