---
id: DA-CON-0024
type: concept
title: Data Migration
domain: Data Migration
layer:
- logical
- physical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.2
created: 2026-09-29
updated: 2026-12-24
sources:
  - "Prudential Regulation Authority and Financial Conduct Authority, Final Notice to TSB Bank plc, 20 December 2022, https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf"
evidence:
  - {type: source-check, ref: "Final Notice 2022, paragraph 4.46", date: 2026-12-24, note: "Grade B, a finding of a public authority. Supports the phases: understand the sources, map, cleanse, extract, transform and load, test these steps, rehearse, and go live. Preserved meaning and traceability in the definition come from practice. Checked by an AI assistant."}
definition: The controlled, one-time or phased transfer of data from source systems to target systems, including mapping, transformation, cleansing, validation and reconciliation, with preserved meaning and traceability.
depends-on:
- '[[Data Lineage]]'
- '[[Data Quality]]'
decided-by:
- '[[Select Data Migration Approach]]'
---

# Data Migration

## Definition

Data Migration is the controlled, one-time or phased transfer of data from source systems to target systems — including mapping, transformation, cleansing, validation and reconciliation — with preserved meaning and traceability.

## Explanation

A migration is a data architecture problem before it is an ETL problem. It requires:

1. **Semantic mapping**: do source and target concepts mean the same? (see [[Semantic Model]])
2. **Profiling**: what is actually in the source? (anti-pattern: [[Migration Without Data Profiling]])
3. **Mapping and transformation** with documented [[Data Lineage]].
4. **Quality treatment**: cleanse at source, in transit, or accept and flag.
5. **Reconciliation**: prove completeness and correctness (counts, sums, samples, business checks).
6. **History**: decide whether history migrates, and in which temporal form.
7. **Cut-over approach**: [[Big Bang Data Migration]] or [[Phased Data Migration]].

## Distinctions

- Migration vs **integration**: migration is transitional and ends; [[Data Integration]] is permanent.
- Migration vs **replication**: replication keeps copies synchronized; it may be a technique used during a phased migration.

## Examples

- Moving policy administration from a legacy mainframe to a package system in three product-line waves.
