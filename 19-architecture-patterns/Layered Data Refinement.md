---
id: DA-PAT-0009
type: pattern
title: Layered Data Refinement
domain: Data Platforms
layer:
- logical
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "Microsoft, What is the medallion lakehouse architecture?, https://learn.microsoft.com/en-us/azure/databricks/lakehouse/medallion"
evidence:
  - {type: source-check, ref: "Microsoft, medallion architecture", date: 2026-12-23, note: "Grade B. Supports: bronze holds raw data, silver validated data and gold data for business users, with quality improving per layer. Does not mention links to concepts or a gate between layers; those are our addition. Checked by an AI assistant."}
summary: Organise an analytical platform in successive layers — raw, conformed, consumption-ready — each with explicit quality, modeling and governance guarantees.
aliases:
- Medallion Architecture
- Bronze-Silver-Gold
realizes:
- '[[Data Platform]]'
part-of:
- '[[Governed Analytical Data Platform]]'
supported-by:
- '[[Data Quality Gate]]'
---

# Layered Data Refinement

## Problem

Analytical platforms mix raw and curated data, so consumers cannot tell what is trustworthy and pipelines become entangled.

## Context

Data lakes, lakehouses and warehouses serving several consumers.

## Forces

- Keep raw data for replay/audit vs. offer curated, governed data.
- Number of layers vs. latency and cost.

## Solution

Define layers with contracts:

| Layer | Also called | Content | Guarantee |
|---|---|---|---|
| Raw | bronze, landing | source data as received, append-only | completeness of receipt, lineage |
| Conformed | silver, integrated | cleansed, integrated, historized, linked to concepts | quality rules passed, semantics mapped |
| Consumption | gold, marts | purpose-built models (e.g. dimensional) | fit for a specific use, owned |

Promotion between layers passes a [[Data Quality Gate]].

## Architecture

```text
Sources → Raw → [gate] → Conformed → [gate] → Consumption → BI / ML / APIs
```

## Advantages

- Replayability; clear trust levels; separation of concerns.

## Disadvantages

- Data duplication; added latency.

## Risks

- Layers named but without guarantees ("gold" that nobody owns).
- Semantic integration postponed indefinitely in the conformed layer.

## When to Use

- Multi-source, multi-consumer analytical platforms.

## When Not to Use

- Single-source operational reporting; virtualization suffices.

## Alternatives

Classic staging–warehouse–mart; [[Data Virtualization]].

## Examples

- Claims data landed raw hourly, conformed with a bitemporal policy model, served as a claims mart.

## Related Decisions

- [[Select Historical Data Strategy]]
