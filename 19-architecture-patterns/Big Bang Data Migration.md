---
id: DA-PAT-0016
type: pattern
title: Big Bang Data Migration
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
updated: 2026-12-24
sources:
  - "AWS Prescriptive Guidance, Best practices for cutting over network traffic during a migration, Cutover stage, https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-migration-cutover/cutover-stage.html"
  - "Microsoft, Migrate from Amazon Cognito to Microsoft Entra External ID, https://learn.microsoft.com/en-us/entra/external-id/customers/migrate-from-cognito-to-external-id"
  - "Prudential Regulation Authority and Financial Conduct Authority, Final Notice to TSB Bank plc, 20 December 2022, https://www.fca.org.uk/publication/final-notices/tsb-bank-plc-2022.pdf"
evidence:
  - {type: source-check, ref: "AWS, Cutover stage, all-at-once approach", date: 2026-12-23, note: "Grade B. Supports: everyone moves at once, with much testing and a clear decision about going back; needed when parts cannot be far apart. Written about moving traffic of whole applications. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, migrating from Cognito, cutover", date: 2026-12-23, note: "Grade B. Supports: only fits with a rehearsal of the whole migration, a short agreed window and the old system kept read-only for a while. Written about moving user accounts. Checked by an AI assistant."}
  - {type: source-check, ref: "Final Notice 2022, paragraphs 2.28 and 4.48 to 4.50", date: 2026-12-24, note: "Grade B, a finding of a public authority. Supports: moving nearly everything in one weekend brings its own risks, among them that a return to the old platform is impossible once people work in the new one. Checked by an AI assistant."}
summary: Migrate all data in a single cut-over event after rehearsals, switching all users from source to target at once.
aliases:
- Single Cut-over Migration
realizes:
- '[[Data Migration]]'
no_example_product: It is a way to plan the work. The tools are the ones that you already have.
---

# Big Bang Data Migration

## Problem

Data must move to a new system, and coexistence is impractical.

## Context

Moderate volumes, tightly coupled data, acceptable downtime window.

## Forces

- Simplicity vs. concentrated risk.

## Solution

Build and rehearse the full migration repeatedly (dress rehearsals with production copies), reconcile each rehearsal, then execute once in a planned window with a go/no-go decision and rollback plan.

## Architecture

```text
Freeze → extract → transform → load → reconcile → go/no-go → switch (or rollback)
```

## Advantages

- No coexistence; simpler design; shorter total duration.

## Disadvantages

- All risk concentrated in one event.

## Risks

- Downtime overrun; rollback infeasible after go-live transactions.

## When to Use

- Data cannot be partitioned; downtime acceptable; rehearsals feasible.

## When Not to Use

- Mission-critical systems without downtime tolerance.

## Alternatives

[[Phased Data Migration]].

## Examples

- Weekend cut-over of an HR system after three rehearsals.

## Related Decisions

- [[Select Data Migration Approach]]
