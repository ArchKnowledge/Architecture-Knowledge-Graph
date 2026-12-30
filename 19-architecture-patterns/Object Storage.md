---
id: DA-PAT-0055
type: pattern
title: Object Storage
domain: Data Platforms
layer:
- physical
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
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models"
  - "Amazon, Blocking public access to your Amazon S3 storage, https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html"
  - "Amazon, Deleting object versions, https://docs.aws.amazon.com/AmazonS3/latest/userguide/DeletingObjectVersions.html"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: very large amounts at low cost, for images, backups and raw data; files are written as a whole, and searching on properties is limited. Checked by an AI assistant."}
  - {type: source-check, ref: "Amazon S3, Blocking public access", date: 2026-12-30, note: "Grade A for Amazon S3. Supports: new storage is closed by default, users can open it, and one setting for the account overrides that. Checked by an AI assistant."}
  - {type: source-check, ref: "Amazon S3, Deleting object versions", date: 2026-12-30, note: "Grade A for Amazon S3. Supports: with versions switched on, a delete keeps the file as an older version, and a rule can remove older versions for good. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/201", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Keep files as whole objects in cheap, almost unlimited storage, and keep what you know about them in a database.
realizes:
- '[[Data Store]]'
supports:
- '[[Data Lake]]'
aliases:
- Blob Storage
- File Store
---

# Object Storage

## Problem

Photos, scans and videos make a database large, slow to back up and expensive.

## Context

Files that are written once and then only read, and raw data for analysis.

## Forces

- Cheap and almost without limit vs. few ways to search.

## Solution

Store each file as an object under a fixed name. Keep the properties, such as owner, date and type, in a database, together with that name. Give access per file, and only for a short time. Use rules to move old files to cheaper storage or to delete them.

## Architecture

```text
Database: scan 551, customer 12, 2026-12-01, name "scans/551.pdf"
Object storage: scans/551.pdf
```

## Advantages

- Low cost, also for very large amounts.
- The database stays small.

## Disadvantages

- A file is replaced as a whole.
- File and database are two places that can start to differ.

## Risks

- A folder is open to everyone by mistake. Block public access for the whole account, and not per folder.
- When older versions are kept, a deleted file is still there as an older version. Set a rule that removes those too.
- The file is deleted but the record is not, or the other way round.

## When to Use

- Large files, and raw data for a [[Data Lake]].

## When Not to Use

- Small pieces of data that change often → [[Relational Database]].

## Alternatives

Small files in the [[Relational Database]], when they must always change together with the record.

## Examples

- An insurer keeps photos of damage in object storage, and the claim in the database.

## Related Decisions

- [[Select Data Store]]
