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
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.4.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Schelter et al., Automating Large-Scale Data Quality Verification, PVLDB 11(12), 2018, pp. 1781-1794, https://doi.org/10.14778/3229863.3229867"
  - "dbt Labs, severity, error_if, and warn_if, https://docs.getdbt.com/reference/resource-configs/severity"
evidence:
  - {type: source-check, ref: "Schelter et al. 2018, sections 3.1 and 6, listing 1", date: 2026-12-23, note: "Grade B. Supports in part: declared checks with a level (error or warning) that run in ingestion pipelines, and producers that stop publishing when data fails. Not covered: quarantine and routing issues to a steward. Checked by an AI assistant."}
  - {type: source-check, ref: "dbt Labs, severity", date: 2026-12-30, note: "Grade A for dbt. Supports: a rule can have one limit for a warning and another for an error. The order, first warn and then block, is our advice. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.4.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/221", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

At each gate, evaluate owned rules (per [[Data Quality Dimension|dimension]]) with a severity: **blocking** (stop/quarantine), **warning** (pass and flag), **info**. Record results as quality metadata and route issues to the owning steward. Give records that are set aside an owner and a deadline, or they stay there and are missing from every report. Set a limit too: when more records fail than normal, hold back the whole load, because the mistake is then probably in the delivery itself.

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

- Rule sprawl; false positives. Start a new rule as a warning, see how often it goes off, and only then let it block. Do not do that where a mistake does direct harm, such as in payments.

## Risks

- Gates that only warn become ignored.

## When to Use

- Any promotion to a trusted layer; migration loads.

## When Not to Use

- Exploratory sandboxes.
- Mistakes that show only in the whole load, such as missing data → [[Check Before Publishing]].

## Alternatives

Downstream reconciliation only (weaker).

## Examples

- Blocking rule "policy has exactly one holder"; warning rule "email present".

## Related Decisions

- [[Select Where Data Quality Is Checked]]
- [[Select Data Migration Approach]]
