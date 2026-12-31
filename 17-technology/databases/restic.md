---
id: DA-TEC-0028
type: technology
title: restic
domain: Technologies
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
  - "restic documentation, Introduction and Removing backup snapshots, https://restic.readthedocs.io/en/stable/"
  - "restic documentation, Backing up, https://restic.readthedocs.io/en/stable/040_backup.html"
evidence:
  - {type: source-check, ref: "restic, Introduction and Removing backup snapshots", date: 2026-12-24, note: "Grade A for the product itself. Supports: backups as snapshots, a rule for how many to keep, and use with storage to which can only be added. Checked by an AI assistant."}
  - {type: source-check, ref: "restic documentation, Backing up, Reading data from a command", date: 2026-12-31, note: "Grade A for the product itself. Supports: the output of a program such as an export of a database can go straight into a backup. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Open-source program that makes encrypted backups of files.
vendor: restic project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Backup Kept Apart]]'
---

# restic

## Purpose

Copy files to another place at fixed times.

## Capabilities

- Keeps several versions as snapshots.
- Removes old versions by a rule that you set.

## Limitations

- It copies files. Do not copy the files of a running database; make an export. restic can save that export directly, without a file in between.
- That nobody can delete a backup has to be arranged in the storage as well.

## Architecture Role

Step between a system and storage in another place.

## Applicable Patterns

[[Backup Kept Apart]]

## Alternatives

The backup function of a platform or database.

## Integration

Is started by a timer, and writes to a disk, a server or [[Object Storage]].

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
