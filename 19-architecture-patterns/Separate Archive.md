---
id: DA-PAT-0074
type: pattern
title: Separate Archive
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
  - "Microsoft, Access tiers for blob data, https://learn.microsoft.com/en-us/azure/storage/blobs/access-tiers-overview"
  - "CCSDS, Reference Model for an Open Archival Information System (OAIS), CCSDS 650.0-M-3, https://public.ccsds.org/Pubs/650x0m3.pdf"
  - "Digital Preservation Coalition, Digital Preservation Handbook, Fixity and checksums, https://www.dpconline.org/handbook/technical-solutions-and-tools/fixity-and-checksums"
  - "Library of Congress, Recommended Formats Statement, Datasets, https://www.loc.gov/preservation/resources/rfs/data.html"
evidence:
  - {type: source-check, ref: "Microsoft, Access tiers, archive access tier", date: 2026-12-24, note: "Grade A for Azure, grade C in general. Supports: storage for old data costs least to keep and more to read; it can take up to 15 hours before the data can be read. Checked by an AI assistant."}
  - {type: source-check, ref: "CCSDS 650.0-M-3, chapters 1 and 2", date: 2026-12-24, note: "Grade B. Supports: digital information gets lost when programs and formats age, and has to be moved to new forms; the information needed to understand it is easiest to collect when the data is made. Checked by an AI assistant."}
  - {type: source-check, ref: "Digital Preservation Coalition, Fixity and checksums", date: 2026-12-30, note: "Grade B. Supports: compare files with their checksums regularly, and replace a damaged copy by a good one. Checked by an AI assistant."}
  - {type: source-check, ref: "Library of Congress, Recommended Formats Statement", date: 2026-12-30, note: "Grade B. Supports: for data sets, text formats that do not depend on one program are preferred, such as CSV. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/213", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Move data that is rarely needed to a cheap, separate place where nobody changes it, with everything that is needed to understand it.
realizes:
- '[[Data Lifecycle]]'
aliases:
- Data Archive
- Cold Storage
- Archive Tier
---

# Separate Archive

## Problem

Data must be kept for years, but it makes the system slow and expensive, and hardly anybody asks for it.

## Context

Closed cases, old contracts, and data of systems that are switched off.

## Forces

- Low costs vs. a quick answer.
- Keeping for long vs. programs and formats that disappear.

## Solution

Move what is closed to separate storage, where it can be read but not changed. Use an open format that can be read without the old program, such as CSV for tables. Add what is needed to understand it: the meaning of the fields, the codes and the source. Keep a list with key words, so that you can find something without opening everything. Check that the copy is complete before you delete the original. Store a checksum with each file and compare it regularly, so that you notice damage. Give the archive an end date too, unless a rule says that the data must be kept for good.

## Architecture

```text
System in use → closed for a year → copy to archive (open format + meaning + end date) → check → delete the original
Request → list of what is in the archive → fetch the file, sometimes after hours
```

## Advantages

- Low cost, and the system in use stays small and quick.
- Few people have access, so less can go wrong.

## Disadvantages

- An answer takes hours or days.
- Fetching data costs money, and so does removing it early from some kinds of storage.

## Risks

- After ten years nobody can read or understand it. Try each year to read something.
- The archive is forgotten when a person asks for their data or its deletion.

## When to Use

- There is a duty or a purpose to keep data, but it is rarely looked at.

## When Not to Use

- People need it every week → [[Old Data Kept in Place]].

## Alternatives

Keep the old system running only for reading. That is easy at first, but it becomes costly and unsafe.

## Examples

- A hospital switches off an old system. The files go to the archive as documents with a list of patient numbers and dates.

## Related Decisions

- [[Select Retention and Archiving Approach]]
