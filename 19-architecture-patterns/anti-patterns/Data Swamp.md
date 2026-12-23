---
id: DA-APT-0007
type: anti-pattern
title: Data Swamp
domain: Data Platforms
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources:
  - "Nargesian et al., Data Lake Management: Challenges and Opportunities, PVLDB 12(12), 2019, https://doi.org/10.14778/3352063.3352116"
  - "Hai, Koutras, Quix & Jarke, Data Lakes: A Survey of Functions and Systems, 2023, https://arxiv.org/abs/2106.09592"
evidence:
  - {type: source-check, ref: "Nargesian et al. 2019, section 1", date: 2026-12-23, note: "Grade B. Supports: without explicit metadata a data lake easily becomes a data swamp. Checked by an AI assistant."}
  - {type: source-check, ref: "Hai et al. 2023, section 1", date: 2026-12-23, note: "Grade B. Supports: ingesting unlike data makes a lake unusable unless there is metadata management and governance. Checked by an AI assistant."}
summary: Data is collected in a data lake without recording its origin, meaning, owner or quality, so nobody can find it or trust it.
mitigated-by:
- '[[Metadata Harvesting]]'
- '[[Data Quality Gate]]'
- '[[Data Contract]]'
---

# Data Swamp

## Problem

The lake grows every day, but people cannot tell what a file contains, where it came from or whether it is right.

## Symptoms

- Users ask colleagues instead of the catalog.
- The same data set is loaded several times under different names.
- Nobody dares to delete anything.

## Root Causes

- "Store everything first, describe it later", and later never comes.
- No owner for each data set.

## Consequences

- Analyses rest on wrong or old data.
- Personal data stays longer than allowed, because nobody knows where it is.
- Storage and search cost grow without use.

## Detection

- Count the data sets without an owner, a description or a known origin.
- Count the data sets that nobody read in the last year.

## Remediation

- Refuse new data without an owner, origin and description.
- Fill the catalog automatically with [[Metadata Harvesting]], and start with the data people use most.
- Remove or archive what nobody claims.

## Alternative Patterns

[[Data Lake]] with a catalog and owners, [[Layered Data Refinement]], [[Data Lakehouse]].

## When It May Be Acceptable

A temporary, private area for an experiment, with a date on which it is deleted.
