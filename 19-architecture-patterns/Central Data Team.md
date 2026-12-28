---
id: DA-PAT-0034
type: pattern
title: Central Data Team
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
updated: 2026-12-28
sources:
  - "Goedegebuure et al., Data Mesh: A Systematic Gray Literature Review, 2024 version, https://arxiv.org/abs/2304.01062"
evidence:
  - {type: source-check, ref: "Goedegebuure et al. 2024, applicability", date: 2026-12-23, note: "Grade B. Supports: a central approach suits organisations with few data sources and uses, few independent teams, or little experience with governance. Checked by an AI assistant."}
summary: One team collects, prepares and delivers data for the whole organisation, while business owners stay accountable for its meaning.
realizes:
- '[[Data Ownership]]'
aliases:
- Centralised Data Ownership
- Centralized Data Team
no_example_product: It divides work between people. No product does that.
---

# Central Data Team

## Problem

Data from several departments must be combined, but the departments have no people who can do that.

## Context

Small and medium-sized organisations, or organisations that are starting with data.

## Forces

- Scarce skills in one place vs. knowledge of the business in the departments.

## Solution

One team builds and maintains all data flows, the platform and the shared models. Each data set still has an owner in the business ([[Data Has an Accountable Owner]]), who decides on meaning, quality and access.

## Architecture

```text
Departments (owners) → central data team (build and maintain) → users
```

## Advantages

- Scarce skills are used well.
- One way of working, one set of definitions.

## Disadvantages

- All requests go through one team.
- The team knows less about the data than the departments.

## Risks

- The team becomes the bottleneck, and departments start their own copies.
- The business leaves ownership to the team, because the team has the data.

## When to Use

- Few data sources and few uses.
- Departments have no people to build and maintain data.

## When Not to Use

- Teams wait for months, and they have the people to do it themselves → [[Federated Data Ownership]].
- The team does not know the data of the departments well enough, and the departments have no people for data → [[Central Team with Embedded Specialists]].

## Alternatives

[[Central Team with Embedded Specialists]], [[Federated Data Ownership]].

## Examples

- A hospital has four data engineers in one team. The head of each clinic owns the definitions.

## Related Decisions

- [[Select Data Ownership Model]]
