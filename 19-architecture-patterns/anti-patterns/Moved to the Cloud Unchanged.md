---
id: DA-APT-0026
type: anti-pattern
title: Moved to the Cloud Unchanged
domain: Data Platforms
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
  - "UK Government, Government Cloud First policy, https://www.gov.uk/guidance/government-cloud-first-policy"
  - "AWS, About the migration strategies, https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html"
evidence:
  - {type: source-check, ref: "GOV.UK, Government Cloud First policy", date: 2026-12-24, note: "Grade B, a government about its own organisations. Supports: do not use the cloud only to host servers, but modernise by using the services that the cloud offers. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, About the migration strategies", date: 2026-12-30, note: "Grade C, a supplier that earns money from such moves. Supports: in a large migration, move first and modernise afterwards. The first source advises to modernise. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/235", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The old servers are copied to a cloud one by one, and everyone waits for the savings.
aliases:
- Lift and Shift Without a Plan
mitigated-by:
- '[[Public Cloud with Managed Services]]'
---

# Moved to the Cloud Unchanged

## Problem

The application runs in the cloud, works the same as before, and costs more.

## Symptoms

- Servers are on day and night, also when nobody works.
- The team still installs updates and makes backups by hand.
- The contract of the old data centre continues.

## Root Causes

- "To the cloud" was the goal, with a date, and without a reason.
- There was no money for the second step.

## Consequences

- Double costs, and no benefit for users.
- People conclude that the cloud does not work.

## Detection

- Compare the bill with the costs before the move, including the work of people.
- Count how many servers still have a name that somebody knows by heart.

## Remediation

- Switch off what is not used, and choose smaller servers.
- Replace the database and backups by managed services first. That often saves the most work.
- Stop the old contract, or bring the application back when a calculation shows that this is better.

## Alternative Patterns

[[Public Cloud with Managed Services]]; [[Cloud and Own Data Centre Together]].

## When It May Be Acceptable

When a data centre closes on a fixed date. Also as a first step when many applications have to move, because changing them all during the move is complicated. In both cases, plan and pay for the second step before you start.
