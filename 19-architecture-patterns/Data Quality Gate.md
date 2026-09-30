---
id: DA-PAT-0010
type: pattern
title: Data Quality Gate
domain: Data Quality
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
publication_tier: community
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
summary: Validate data against explicit quality rules at defined points in a data flow and block, quarantine or flag data that fails, with evidence recorded.
aliases:
- Quality Firewall
realizes:
- '[[Quality Is Managed at the Source]]'
measured-by:
- '[[Data Quality Dimension]]'
---

# Data Quality Gate

## Problem

Bad data propagates silently to consumers and is discovered late.

## Context

Pipelines between layers, producer interfaces, migrations.

## Forces

- Blocking protects consumers but can halt the business.
- Rule maintenance effort.

## Solution

At each gate, evaluate owned rules (per [[Data Quality Dimension|dimension]]) with a severity: **blocking** (stop/quarantine), **warning** (pass and flag), **info**. Record results as quality metadata and route issues to the owning steward.

## Architecture

```text
Input → rule engine (rules from contract/catalog) → pass → next layer
                                               ↘ fail(blocking) → quarantine + issue
                                               ↘ fail(warning) → pass + flag
```

This repository applies the same pattern to knowledge: VALID / WARNING / BLOCKING ERROR.

## Advantages

- Early detection; measurable quality; evidence for audits.

## Disadvantages

- Rule sprawl; false positives.

## Risks

- Gates that only warn become ignored.

## When to Use

- Any promotion to a trusted layer; migration loads.

## When Not to Use

- Exploratory sandboxes.

## Alternatives

Downstream reconciliation only (weaker).

## Examples

- Blocking rule "policy has exactly one holder"; warning rule "email present".

## Related Decisions

- [[Select Data Migration Approach]]
