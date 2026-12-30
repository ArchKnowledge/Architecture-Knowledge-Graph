---
id: DA-APT-0009
type: anti-pattern
title: Data Silos by Design
domain: Data Governance
layer:
- business
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Dehghani, Data Mesh Principles and Logical Architecture, 2020, https://martinfowler.com/articles/data-mesh-principles.html"
  - "Goedegebuure et al., Data Mesh: A Systematic Gray Literature Review, 2024 version, https://arxiv.org/abs/2304.01062"
evidence:
  - {type: source-check, ref: "Dehghani 2020", date: 2026-12-23, note: "Grade C. Supports: without rules for all, separate data products become data that does not fit together. Checked by an AI assistant."}
  - {type: source-check, ref: "Goedegebuure et al. 2024, applicability", date: 2026-12-23, note: "Grade B. Supports: without mature governance, decentralised data leads to silos. Checked by an AI assistant."}
  - {type: source-check, ref: "Dehghani, Data Mesh Principles, federated computational governance", date: 2026-12-30, note: "Grade C, the expert who proposed data mesh. Supports: the platform carries out the shared rules automatically. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Every team builds its own data in its own way, without shared rules, so the data of two teams can no longer be combined.
mitigated-by:
- '[[Data Contract]]'
- '[[Decision Rights Model]]'
---

# Data Silos by Design

## Problem

Teams get full freedom over their data. Each one makes sensible choices for itself, and together they do not fit.

## Symptoms

- Two teams use different numbers for the same customer.
- Every question that crosses teams becomes a project.
- Each team buys its own tools.

## Root Causes

- "Decentralised" was understood as "no shared rules".
- Nobody is responsible for what crosses the borders of a team.

## Consequences

- Reports for the whole organisation contradict each other.
- The organisation goes back to one central team, and the bottleneck returns.

## Detection

Try to combine the customers of two teams, and count how many do not match.

## Remediation

Decide centrally on a short list: identifiers that cross teams, how data is described and found, access and privacy, minimum quality. Leave the rest to the teams. Let the shared platform check the common rules automatically where possible. See [[Federated Data Ownership]].

## Alternative Patterns

[[Federated Data Ownership]] with its short list of shared rules. [[Central Data Team]] when nobody can keep such rules.

## When It May Be Acceptable

When the teams never share data, for example in companies that are run separately.
