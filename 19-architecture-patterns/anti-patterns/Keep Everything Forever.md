---
id: DA-APT-0016
type: anti-pattern
title: Keep Everything Forever
domain: Data Lifecycle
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
review_cycle: annual
review_date: 2027-11-08
sources:
  - "Regulation (EU) 2016/679 (GDPR), Official Journal of the European Union, https://eur-lex.europa.eu/eli/reg/2016/679/oj"
  - "The National Archives (UK), Disposing of records, https://www.nationalarchives.gov.uk/information-management/manage-information/policy-process/disposal/"
evidence:
  - {type: source-check, ref: "GDPR, article 5(1)(e) and article 17", date: 2026-12-24, note: "Grade A for personal data in the European Union. Supports: data that points to a person may not be kept for longer than its purpose needs. Article 5(1)(e), read in the text of the EU Publications Office. Checked by an AI assistant."}
  - {type: source-check, ref: "The National Archives, Disposing of records", date: 2026-12-24, note: "Grade B. Supports: keep information only for as long as it is needed; getting rid of it is an important part of managing it. Checked by an AI assistant."}
summary: Nothing is ever deleted, because storage is cheap and the data may be useful one day.
aliases:
- Data Hoarding
- Endless Retention
---

# Keep Everything Forever

## Problem

Nobody decides how long data is kept, so everything stays.

## Symptoms

- "Storage costs nothing" is the answer to every question about deletion.
- Customers who left fifteen years ago are still in the search results.
- Nobody can say which systems hold data about one person.

## Root Causes

- There is no [[Retention Period]], or it exists only on paper.
- Deleting feels dangerous, and nobody is asked to do it.

## Consequences

- When data is stolen, far more people are affected than necessary.
- Personal data stays longer than the [[GDPR]] allows.
- Every search, copy and migration takes longer.
- In a dispute, all of it may have to be searched.

## Detection

- Look up the oldest record in each system, and ask why it is there.
- Ask when data was last deleted, and by which rule.

## Remediation

- Begin with one kind of personal data that nobody uses.
- Write down its [[Retention Period]] with the [[Data Owner]].
- Let the system do the work: [[Deletion on Schedule]].
- Set the end date when new data comes in, not years later.

## Alternative Patterns

[[Deletion on Schedule]], [[Separate Archive]], [[Anonymisation]].

## When It May Be Acceptable

Data without personal data that is unique and small, such as measurements of the weather, and archives that a law sets up to keep everything.
