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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "restic documentation, Introduction and Removing backup snapshots, https://restic.readthedocs.io/en/stable/"
evidence:
  - {type: source-check, ref: "restic, Introduction and Removing backup snapshots", date: 2026-12-24, note: "Grade A for the product itself. Supports: backups as snapshots, a rule for how many to keep, and use with storage to which can only be added. Checked by an AI assistant."}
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

- It copies files. Export a running database first, or use the tool of the database.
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
