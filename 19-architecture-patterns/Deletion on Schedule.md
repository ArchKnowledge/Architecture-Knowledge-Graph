---
id: DA-PAT-0073
type: pattern
title: Deletion on Schedule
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "AWS, Managing the lifecycle of objects, Amazon S3 User Guide, https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lifecycle-mgmt.html"
  - "PostgreSQL documentation, Table Partitioning, https://www.postgresql.org/docs/current/ddl-partitioning.html"
  - "The National Archives (UK), Disposing of records, https://www.nationalarchives.gov.uk/information-management/manage-information/policy-process/disposal/"
evidence:
  - {type: source-check, ref: "AWS, Managing the lifecycle of objects", date: 2026-12-24, note: "Grade A for Amazon S3, grade C in general. Supports: a rule can delete data by itself after a set time, also data that was already there. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, Table Partitioning", date: 2026-12-24, note: "Grade A for PostgreSQL. Supports: when data is divided by time, removing an old part is much faster than deleting its rows. Checked by an AI assistant."}
  - {type: source-check, ref: "The National Archives, Disposing of records", date: 2026-12-24, note: "Grade B. Supports: dispose of information that is no longer needed, on purpose and with a clear view of duties to keep it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/213", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let the system delete data by itself when its retention period ends, everywhere, and record that it happened.
realizes:
- '[[Retention Period]]'
constrained-by:
- '[[GDPR]]'
mitigates:
- '[[Keep Everything Forever]]'
aliases:
- Automatic Deletion
- Data Purging
- Time to Live
no_example_product: It is a way to plan the work. The tools are the ones that you already have.
---

# Deletion on Schedule

## Problem

Everyone agrees that old data should go, but deleting it by hand is nobody's work.

## Context

Data with a clear end date, and systems that you can set up or program.

## Forces

- Gone means gone vs. fear of needing it later.

## Solution

Store the start of the period with the data. Let a job run every day or month that deletes what is past its end. Skip data that is under a [[Legal Hold]]. List the copies too: reports, exports, test systems and the data platform. Record how many records were deleted, of which kind and by which rule, but not their content.

## Architecture

```text
Daily job: end date passed? → on hold? → no → delete here and in the copies → write down number, kind and rule
                                       → yes → skip
```

## Advantages

- Happens without anyone having to think of it.
- You can show that you keep to your own rules.
- Less data to protect, to search and to move.

## Disadvantages

- It cannot be undone.
- Copies in other systems need their own job.

## Risks

- A mistake in the rule deletes too much. Begin by only listing what would go. After that, let the job stop and ask a person when it wants to delete far more than usual.
- Deleted data comes back when a backup is restored. Run the job again after each restore.
- Records that point to a deleted record stop working.

## When to Use

- At the end of the period for which data is kept, wherever it is stored.
- There is no duty and no purpose left.

## When Not to Use

- A dispute, investigation or audit needs the data → [[Legal Hold]].
- Totals are still useful. Then make them first, with [[Anonymisation]], and delete the original data after that.

## Alternatives

[[Crypto-Shredding]], when single records cannot be removed.

## Examples

- Camera images are deleted after a few weeks, unless an incident has been reported.

## Related Decisions

- [[Select Retention and Archiving Approach]]
