---
id: DA-APT-0014
type: anti-pattern
title: Repair in Every Report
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "UK Government, The Government Data Quality Framework: guidance, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "UK Government, The Government Data Quality Framework, 2020, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework"
evidence:
  - {type: source-check, ref: "UK Government 2020, guidance", date: 2026-12-24, note: "Grade B. Supports: superficial repairs become part of the daily work and cost time, while the cause at the source stays. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government 2020, principles", date: 2026-12-24, note: "Grade B. Supports: symptoms are often treated instead of causes, which wastes money. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Everyone who uses the data repairs the same mistakes again, each in their own way, and the source stays wrong.
aliases:
- Downstream Data Fixes
- Sticking-Plaster Fix
violates:
- '[[Quality Is Managed at the Source]]'
---

# Repair in Every Report

## Problem

The source delivers mistakes. Each report maker repairs them in their own report.

## Symptoms

- Two reports about the same thing give different totals.
- Formulas are full of exceptions, such as "if region is X, make it Y".
- The team that owns the source has never heard of the problem.

## Root Causes

- Repairing it yourself is faster than reporting it.
- Nobody is responsible for the data at the source.

## Consequences

- The same work is done many times.
- The repairs differ, and nobody has an overview of them.

## Detection

- Search reports and queries for the same exceptions.
- Ask report makers what they always correct first.

## Remediation

- Collect the repairs, and count how many places make each one.
- Repair the cause at the source; see [[Check at Entry]].
- If the source cannot change, repair it once in a shared place, keep the original value, and write that down.

## Alternative Patterns

[[Check at Entry]], [[Data Quality Gate]], [[Check Before Publishing]].

## When It May Be Acceptable

For a one-time analysis, when you tell the owner of the source about the mistake.
