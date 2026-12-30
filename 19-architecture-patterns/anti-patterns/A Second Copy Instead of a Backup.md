---
id: DA-APT-0027
type: anti-pattern
title: A Second Copy Instead of a Backup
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
updated: 2026-12-30
sources:
  - "Google, Site Reliability Engineering, chapter 26, Data integrity, https://sre.google/sre-book/data-integrity/"
  - "AWS, Disaster recovery options in the cloud, https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html"
evidence:
  - {type: source-check, ref: "Google, Site Reliability Engineering, chapter 26", date: 2026-12-24, note: "Grade C, one company about its own practice. Supports: copying to several servers is not the same as being able to recover. A wrong change or deletion reaches all copies. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Disaster recovery options in the cloud", date: 2026-12-24, note: "Grade C, a vendor on a subject wider than its product. Supports: continuous copying may not protect against damaged data or deletion on purpose. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good, without changes, given on a short description. Whether the reviewer read the whole page was not asked."}
summary: A running second copy counts as the backup, until a mistake is copied along.
aliases:
- Replication as Backup
mitigated-by:
- '[[Backup Kept Apart]]'
---

# A Second Copy Instead of a Backup

## Problem

"We have two copies, so we do not need a backup." Then somebody deletes a table, and a second later it is gone in both.

## Symptoms

- Nobody can say how the data looked yesterday.
- The same account can delete both copies.

## Root Causes

- Failure of equipment was the only accident that people thought of.
- The second copy was expensive, so it has to do everything.

## Consequences

- A mistake, a faulty update or an attacker destroys everything at once.

## Detection

- Ask: "Restore the data of last Tuesday." If that cannot be done, there is no backup.

## Remediation

- Add a copy in another place that nobody can change or delete.
- Restore it as a test before you trust it.

## Alternative Patterns

[[Backup Kept Apart]]; [[Recovery to Any Moment]].

## When It May Be Acceptable

For data that you can build again completely; see [[Rebuild From the Source]].
