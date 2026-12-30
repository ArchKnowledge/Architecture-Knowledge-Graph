---
id: DA-APT-0005
type: anti-pattern
title: Migration Without Data Profiling
domain: Data Migration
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
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Microsoft, Suggested workflow for a complex data migration, https://learn.microsoft.com/en-us/power-platform/architecture/key-concepts/data-migration/workflow-complex-data-migration"
  - "The National Archives (UK), Migrating information between records management systems, 2017, https://cdn.nationalarchives.gov.uk/documents/information-management/edrms.pdf"
evidence:
  - {type: source-check, ref: "Microsoft, complex data migration, data analysis", date: 2026-12-23, note: "Grade B. Supports: many migrations become complex because the data was not analysed first; run queries on the source to see which columns are really used. Checked by an AI assistant."}
  - {type: source-check, ref: "The National Archives 2017, questions about data quality", date: 2026-12-23, note: "Grade B. Supports: ask before the migration whether the source has quality problems. Neither source describes the damage to history that this object names. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Migration mappings are designed from documentation and schema only, without profiling the actual source data.
causes:
- '[[Overloaded Attribute]]'
mitigated-by:
- '[[Data Quality Gate]]'
- '[[Phased Data Migration]]'
---

# Migration Without Data Profiling

## Problem

Mappings assume documented behaviour; actual data contains undocumented codes, overloaded fields and invalid combinations.

## Symptoms

- Load failures late in the project; manual fix lists; reconciliation that never balances.

## Root Causes

- Schedule pressure; source access restrictions; overconfidence in documentation.

## Consequences

- Delays, data loss, corrupted history in the target.

## Detection

- No profiling results linked to mapping specifications.

## Remediation

- Profile the real data and not a test set, because a test set rarely holds the odd cases. Protect personal data while you do: limit who can see it, and look at counts and patterns where that is enough.
- Profile again shortly before the move, because the data keeps changing.
- Profile early (value distributions, nulls, patterns, referential integrity); revise mappings; add [[Data Quality Gate|quality gates]] to rehearsals.

## Alternative Patterns

[[Phased Data Migration]] (learning between waves), [[Big Bang Data Migration]] with repeated rehearsals.

## When It May Be Acceptable

Tiny, fully understood data sets.
