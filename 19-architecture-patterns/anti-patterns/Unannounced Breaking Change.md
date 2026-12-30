---
id: DA-APT-0013
type: anti-pattern
title: Unannounced Breaking Change
domain: Data Integration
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
  - "Google, AIP-180 Backwards compatibility, https://google.aip.dev/180"
  - "Microsoft, Web API design best practices, Azure Architecture Center, page dated 2025-03-27, https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design"
evidence:
  - {type: source-check, ref: "Google, AIP-180", date: 2026-12-24, note: "Grade C, a company about its own rules. Supports: programs also depend on behaviour that nobody wrote down, so a change in meaning breaks them too. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Web API design, section on versioning", date: 2026-12-24, note: "Grade C, a supplier. Supports: removing or renaming fields can stop existing programs from working, and you do not control programs of partners. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Web API design best practices", date: 2026-12-30, note: "Grade C, a supplier. Supports: do not offer an interface that mirrors the internal structure of a database. It is about programs that call each other, not about reading tables. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Somebody changes the structure or meaning of shared data, and the users find out when something breaks.
aliases:
- Breaking Change without Notice
- Schema Drift
---

# Unannounced Breaking Change

## Problem

A team renames a column or gives a field another meaning. The users of the data hear it from their own error messages, or not at all.

## Symptoms

- Reports are empty on Monday morning.
- A total suddenly drops by a fifth, and nobody can explain it.

## Root Causes

- The owner does not know who uses the data.
- Others read straight from internal tables that were never meant to be shared.
- No tool or person checks changes.

## Consequences

- Repairs under pressure, and wrong figures that were already used.
- Users copy the data to protect themselves, and copies start to differ.

## Detection

- Compare the structure with that of yesterday, every day.
- Watch for sudden jumps in counts and totals. A changed meaning shows up only there.

## Remediation

- Record who uses the data, in a [[Data Contract]].
- Do not let others read your internal tables. Give them a separate, agreed format; see [[Published Source Format]].
- Let a tool stop breaking changes; see [[Compatible Changes Only]].
- For changes that must break something, use [[Parallel Change]] or [[Versions Side by Side]].

## Alternative Patterns

[[Compatible Changes Only]], [[Parallel Change]], [[Versions Side by Side]].

## When It May Be Acceptable

Data that is marked as a trial, when every user knows that it can change at any time.
