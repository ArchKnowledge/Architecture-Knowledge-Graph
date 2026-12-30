---
id: DA-PAT-0090
type: pattern
title: File Exchange
domain: Data Integration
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
  - "Hohpe & Woolf, File Transfer, Enterprise Integration Patterns, https://www.enterpriseintegrationpatterns.com/patterns/messaging/FileTransferIntegration.html"
  - "UK Government, Tabular data standard, https://www.gov.uk/government/publications/recommended-open-standards-for-government/tabular-data-standard"
  - "Kunze et al., RFC 8493 The BagIt File Packaging Format, 2018, https://www.rfc-editor.org/rfc/rfc8493.html"
evidence:
  - {type: source-check, ref: "Enterprise Integration Patterns, File Transfer", date: 2026-12-24, note: "Grade C, a much used book by recognised authors. Supports: programs hand over data in files, made at regular moments, in a format that both can read. Checked by an AI assistant."}
  - {type: source-check, ref: "GOV.UK, Tabular data standard", date: 2026-12-24, note: "Grade B. Supports: a simple standard for tables in text files, with rules for characters, line ends and column names. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 8493, BagIt", date: 2026-12-30, note: "Grade B, a format for handing over files. Supports: checksums that go with the files give high confidence against damage, but do not protect against an active attack. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/207", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Hand over a file at agreed moments, in an agreed format, through a protected place.
realizes:
- '[[Data Integration]]'
governed-by:
- '[[Data Sharing Agreement]]'
aliases:
- File Transfer
- Scheduled File Delivery
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# File Exchange

## Problem

A partner needs a set of data now and then, and the two organisations have little technology in common.

## Context

Once a day or less often, and the whole set at a time.

## Forces

- Works with everybody vs. a copy you no longer control.

## Solution

Agree on the format, the moment and the place. Send only the fields that the purpose needs. Use a protected place that both sides sign in to, and never an attachment to a message. Put the date and the number of records with the file, so that the receiver can see whether it is complete. Add a checksum, which shows whether the file was damaged on the way. Against deliberate changes you need a signature. Give the file its final name only when it is complete, or the receiver may load half a file. Delete the file from the place after collection.

## Architecture

```text
Sender → file + date + number of records → protected place → receiver checks and loads it
```

## Advantages

- Every organisation can do it.
- The two systems never have to be available at the same time.

## Disadvantages

- The data is as old as the last file.
- After delivery, a complete copy is outside your control.

## Risks

- A person carries on with the wrong or an old file.
- A file remains in the place for years.

## When to Use

- A regular delivery of a whole set.
- The partner cannot use anything more modern.

## When Not to Use

- The partner needs one item at a time → [[Partner Interface]].
- Neither side may see the records of the other → [[Data Clean Room]].

## Alternatives

[[Live Data Share]]; [[Partner Interface]].

## Examples

- An employer sends the list of new members to a pension fund every month.

## Related Decisions

- [[Select Data Sharing Between Organisations]]
