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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
review_cycle: annual
review_date: 2027-11-08
sources:
  - "Microsoft, Understand data models, Azure Architecture Center, page dated 2025-08-21, https://learn.microsoft.com/en-us/azure/architecture/data-guide/technology-choices/understand-data-store-models"
evidence:
  - {type: source-check, ref: "Microsoft, Understand data models", date: 2026-12-24, note: "Grade A for Azure services, grade C in general. Supports: very large amounts at low cost, for images, backups and raw data; files are written as a whole, and searching on properties is limited. Checked by an AI assistant."}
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

- A folder is open to everyone by mistake.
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
