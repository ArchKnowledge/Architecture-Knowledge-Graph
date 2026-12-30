---
id: DA-PAT-0024
type: pattern
title: Data Masking
domain: Data Security & Privacy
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
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Microsoft, Dynamic data masking, SQL Server documentation, page dated 2026-11-24, https://learn.microsoft.com/en-us/sql/relational-databases/security/dynamic-data-masking"
evidence:
  - {type: source-check, ref: "Microsoft, Dynamic data masking, overview and security note", date: 2026-12-23, note: "Grade A for SQL Server, grade C for masking in general. Supports: the stored data does not change, privileged users see the real values, and users who can write their own queries can still find out masked values. No archived copy saved yet. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/209", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Show users only a part of a sensitive value, or none of it, while the stored data stays complete.
aliases:
- Dynamic Data Masking
depends-on:
- '[[Role-Based Access Control]]'
realizes:
- '[[Data Protection by Design]]'
---

# Data Masking

## Problem

Employees need a record to do their work, but not every sensitive field in it.

## Context

Service desks, administration screens and support on production data.

## Forces

- Enough detail to do the work vs. as little exposure as possible.

## Solution

Hide or shorten sensitive fields when data is shown, for example only the last four digits of an account number. Rules per role decide who sees the complete value. Apply them in the database or on the server, before the data goes to the screen. Otherwise the complete value is still in the browser, where a user can find it. The stored value does not change.

## Architecture

```text
Stored data (complete) → masking rule per role → screen or report (partly hidden)
```

## Advantages

- Existing screens and queries keep working.
- Quick to introduce, field by field.

## Disadvantages

- The complete data is still there, so the storage needs full protection.
- Every sensitive field needs a rule.

## Risks

- Users who can write their own queries can find a masked value by trying values in a filter.
- Copies and exports made with a privileged account contain the real values.

## When to Use

- Users work with single records through fixed screens or reports and do not need every field.

## When Not to Use

- Data goes to analysts who write their own queries → [[Pseudonymisation]].
- Data leaves the organisation → [[Anonymisation]] or [[Pseudonymisation]].

## Alternatives

[[Pseudonymisation]], or leaving the field out.

## Examples

- A service desk sees `**** **** **** 4821` and the name of the customer.

## Related Decisions

- [[Select Personal Data Protection Technique]]
