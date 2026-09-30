---
id: DA-ACR-0003
type: assessment-criterion
title: Architecture Layers Are Separated
domain: Architecture
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
publication_tier: professional
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-09-29
updated: 2026-09-29
review_cycle: semiannual
review_date: 2027-03-29
sources: []
evidence: []
summary: Are semantic, information, logical and physical decisions taken and documented at their own layer by the right roles?
scoring: qualitative
maturity_level: 3
assesses:
- '[[Architecture Layer]]'
part-of:
- '[[Data Architecture Practice Assessment]]'
---

# Architecture Layers Are Separated

## Question

Are semantic, information, logical and physical decisions taken and documented at their own layer by the right roles?

## Criterion

Artifacts exist per layer; decisions state their layer; roles per layer are defined.

## Evidence

Model inventory per layer; ADR layer fields; role descriptions.

## Scoring Mechanism

Qualitative: absent / partial / established, with evidence narrative.

## Interpretation

'Absent' indicates [[Physical-Model-First Design]].

## Recommended Actions

Adopt the [[Architecture Layer]] model and [[Decision Rights Model]].

## Related Maturity Level

Evidences level 3 of the practice maturity scale (see [[Data Architecture Practice Assessment]]).
