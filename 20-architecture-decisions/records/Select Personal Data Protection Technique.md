---
id: DA-ADR-0014
type: decision
title: Select Personal Data Protection Technique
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
evidence: []
summary: Reusable decision record for choosing between anonymisation, pseudonymisation, masking and identifiable data, and for planning deletion.
decision_status: proposed
decided-by:
- '[[Data Owner]]'
supported-by:
- '[[Personal Data Protection Decision Tree]]'
constrained-by:
- '[[GDPR]]'
decides:
- '[[Governed Analytical Data Platform]]'
---

# Select Personal Data Protection Technique

## Context

Personal data will be used for a new purpose, or by new people. Decision archetype.

## Problem

How much of the personal data does this purpose need, and how is the rest removed or hidden?

## Options

1. [[Anonymisation]]
2. [[Pseudonymisation]]
3. [[Data Masking]]
4. Identifiable data with strict access rules

For data that must be stored where records cannot be deleted: add [[Crypto-Shredding]].

## Evaluation Criteria

Need for records per person; need for the identity; harm after a leak; ways to recognise a person; duties to delete; effort.

## Trade-offs

The less the data says about a person, the smaller the risk and the less you can do with it. Only anonymous data falls outside the [[GDPR]] for everybody. Pseudonymised data stays personal data for whoever can link it to a person; for a recipient who cannot, this has to be judged per case, see [[Pseudonymisation]].

## Decision

Pending — per context. The [[Data Owner]] decides, with advice from the [[Privacy Specialist]].

## Consequences

For your own organisation, every option except anonymisation keeps the duties for personal data, such as a legal basis, a retention period and the handling of requests.

## Assumptions

- There is a legal basis for the purpose. This decision does not check that.

## Constraints

- The [[GDPR]] asks for data protection by design, and by default for only the data that each purpose needs (article 25).
- Legal interpretation belongs to the [[Privacy Specialist]] and legal counsel.

## Related Architecture

- [[Governed Analytical Data Platform]]
- [[Data Lifecycle]]
