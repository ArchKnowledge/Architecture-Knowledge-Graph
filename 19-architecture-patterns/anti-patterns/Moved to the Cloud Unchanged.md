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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "UK Government, Government Cloud First policy, https://www.gov.uk/guidance/government-cloud-first-policy"
evidence:
  - {type: source-check, ref: "GOV.UK, Government Cloud First policy", date: 2026-12-24, note: "Grade B, a government about its own organisations. Supports: do not use the cloud only to host servers, but modernise by using the services that the cloud offers. Checked by an AI assistant."}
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

When a data centre closes on a fixed date. Plan and pay for the second step before you start.
