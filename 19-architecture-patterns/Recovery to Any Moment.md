---
id: DA-PAT-0121
type: pattern
title: Recovery to Any Moment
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
  - "PostgreSQL documentation, Continuous archiving and point-in-time recovery, https://www.postgresql.org/docs/current/continuous-archiving.html"
  - "Amazon Web Services, Backup retention period, Amazon RDS User Guide, https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithAutomatedBackups.BackupRetention.html"
evidence:
  - {type: source-check, ref: "PostgreSQL, Continuous archiving and point-in-time recovery", date: 2026-12-24, note: "Grade A for PostgreSQL. Supports: a base copy with the log of all changes makes it possible to restore the database to its state at any time since that copy. Checked by an AI assistant."}
  - {type: source-check, ref: "Amazon Web Services, Backup retention period", date: 2026-12-30, note: "Grade A for this platform. Supports: automatic backups are kept for 35 days at most. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/213", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep a full copy and the log of all changes since, so that you can return to the moment just before a mistake.
realizes:
- '[[Recovery Objectives]]'
aliases:
- Point-in-Time Recovery
- Continuous Archiving
---

# Recovery to Any Moment

## Problem

Somebody deletes the wrong orders at 14:05. The backup of last night misses a whole day of work.

## Context

Data that changes all day, in a database that writes a log of its changes.

## Forces

- Lose almost nothing vs. store all changes and be able to replay them.

## Solution

Make a full copy regularly, and store the log of changes continuously in another place. After a mistake, restore the copy beside the live system, and replay the log until just before the mistake. Take the missing data from there, or switch over. Set how far back you can go, for example 14 days. Keep older backups as well, because some mistakes are found later than that. Practise it, because the steps are harder than restoring a copy.

## Architecture

```text
full copy (Sunday) + log of changes ──► replay until 14:04 ──► database as it was before the mistake
```

## Advantages

- Loses minutes instead of a day.
- You choose the moment.

## Disadvantages

- More storage, and more steps when it matters.
- Replaying a long log takes time.

## Risks

- One missing piece of the log stops the replay. Watch that every piece arrives.
- The log is stored beside the database, and is lost with it.

## When to Use

- Losing the changes of a day is too much.

## When Not to Use

- The data changes once a day → [[Backup Kept Apart]].

## Alternatives

[[Backup Kept Apart]], made more often.

## Examples

- A web shop returns to one minute before a faulty update, and enters the last orders again.

## Related Decisions

- [[Select Backup and Recovery Approach]]
