---
id: DA-APT-0018
type: anti-pattern
title: Own Code List in Every System
domain: Reference Data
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
updated: 2026-12-31
sources:
  - "UK Cabinet Office, Use consistent country codes, Open standards for government, https://www.gov.uk/government/publications/open-standards-for-government/country-codes"
  - "UK Government Digital Service and Central Digital and Data Office, Publish reference data for use across government, 2021, https://www.gov.uk/guidance/publish-reference-data-for-use-across-government"
evidence:
  - {type: source-check, ref: "GOV.UK, Use consistent country codes", date: 2026-12-24, note: "Grade B. Supports: different names and spellings for countries make data sets inconsistent; one standard list prevents this and double work. Checked by an AI assistant."}
  - {type: source-check, ref: "GOV.UK, Publish reference data for use across government", date: 2026-12-24, note: "Grade B. Supports: make reference data from one trusted source, and reuse what exists. Checked by an AI assistant."}
  - {type: source-check, ref: "GOV.UK, Publish reference data for use across government, on history", date: 2026-12-31, note: "Grade B. Supports: keep a history of changes, and keep expired versions available. Not covered: giving an old code a new meaning. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/239", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Each system keeps its own version of the same list, so the same code means different things, or the same thing has different codes.
aliases:
- Duplicated Code Lists
- Code List Sprawl
---

# Own Code List in Every System

## Problem

Each project types in its own list of countries, departments or statuses.

## Symptoms

- "NL", "NLD", "Holland" and "31" all occur in one report.
- A total per region differs per system.
- After a reorganisation, somebody changes the departments in twelve places.

## Root Causes

- Nobody is the owner of the list.
- A list looks too small to discuss.

## Consequences

- Every report and interface contains its own translation.
- Codes are guessed, and wrong guesses are not noticed.
- A change takes weeks and is never complete.

## Detection

- Search the databases for tables with country, currency or status in the name.
- Compare the number of values in each of them.

## Remediation

- Begin with the list that costs the most time now.
- Look for a standard first: [[Adopted Standard Code List]].
- Appoint an owner, and publish one list: [[Published Code List]].
- Give systems that cannot change a translation: [[Code List Mapping]].
- Keep old codes with an end date, so that old reports can still be read. Never give an old code a new meaning.

## Alternative Patterns

[[Adopted Standard Code List]], [[Published Code List]], [[Reference Data Hub]].

## When It May Be Acceptable

Values that never leave the application; see [[Code List Inside One Application]].
