---
id: DA-APT-0025
type: anti-pattern
title: Services That Must Be Released Together
domain: Architecture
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
  - "Amazon Web Services, Shared-database-per-service pattern, https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/shared-database.html"
  - "DORA, Loosely coupled teams, https://dora.dev/capabilities/loosely-coupled-teams/"
evidence:
  - {type: source-check, ref: "AWS, Shared-database-per-service pattern", date: 2026-12-24, note: "Grade A for this platform. Supports: with one shared database, a change for one service has to be agreed with the others, and services can block each other while they run. Checked by an AI assistant."}
  - {type: source-check, ref: "DORA, Loosely coupled teams", date: 2026-12-24, note: "Grade B, research on software teams. Supports: teams do better when they can test and release their work without waiting for others; in many organisations, services are hard to test and release. Checked by an AI assistant."}
  - {type: source-check, ref: "DORA, Loosely coupled teams, on versioned interfaces", date: 2026-12-30, note: "Grade B, research on software teams. Supports: make interfaces with versions, and change data and structure so that the old version keeps working. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/235", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The application has been divided into services, but one change still touches many of them, so they are released on the same evening.
aliases:
- Distributed Monolith
mitigated-by:
- '[[One Application with Modules]]'
- '[[Bounded Context]]'
---

# Services That Must Be Released Together

## Problem

You pay for separate services, and get the waiting of one application.

## Symptoms

- A normal change needs new versions of three or more services.
- Services read and write the same tables.
- When one service is down, nothing works.
- There is a calendar for the common release.

## Root Causes

- The borders follow technical layers or the old tables, and not the business.
- The data was not divided, because that was the hard part.

## Consequences

- Each change costs more than before.
- Errors are harder to find, because a request goes through many services.

## Detection

- Take the last twenty changes. How many services did each one touch?
- Stop one service in a test. What still works?

## Remediation

- Join services that always change together. That is progress, not failure.
- Make changes so that old and new versions work together for a while; see [[Parallel Change]]. Then each service can be released on its own.
- Give each table one owner, and let others use its interface or events.
- Move work that can wait to messages; see [[Select Interaction Style Between Systems]].

## Alternative Patterns

[[One Application with Modules]]; [[Separate Services per Domain]].

## When It May Be Acceptable

For a short time, halfway through a planned division, with an end date.
