---
id: DA-PAT-0092
type: pattern
title: Live Data Share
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
  - "Delta Lake project, Delta Sharing Protocol, https://github.com/delta-io/delta-sharing/blob/main/PROTOCOL.md"
  - "AWS, Data sharing in Amazon Redshift, https://docs.aws.amazon.com/redshift/latest/dg/datashare-overview.html"
  - "Snowflake, Share data securely across regions and cloud platforms, https://docs.snowflake.com/en/user-guide/secure-data-sharing-across-regions-platforms"
evidence:
  - {type: source-check, ref: "Delta Sharing Protocol, Overview and Concepts", date: 2026-12-24, note: "Grade A for this protocol. Supports: an open way to give a receiver access to a part of a data set in the cloud, with short-lived access to the files and without the receiver needing the same platform. Checked by an AI assistant."}
  - {type: source-check, ref: "AWS, Data sharing in Amazon Redshift", date: 2026-12-24, note: "Grade C, a supplier. Supports: others read the present data without a copy, and see changes at once; the owner decides which tables. Checked by an AI assistant."}
  - {type: source-check, ref: "Snowflake, Share data securely across regions", date: 2026-12-30, note: "Grade A for Snowflake. Supports: sharing with another region or cloud works by replication, and you have to check whether the law allows the data to be there. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/207", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Give the receiver the right to read a chosen part of your tables where they are, without sending a copy.
realizes:
- '[[Data Integration]]'
governed-by:
- '[[Data Sharing Agreement]]'
aliases:
- Data Share
- Zero-Copy Sharing
---

# Live Data Share

## Problem

A partner needs large tables for analysis, and copies are always old.

## Context

The data is on a platform that can share tables, and the partner can read what it offers.

## Forces

- Always up to date vs. dependence on each other's technology.

## Solution

Make a separate set of tables or views for the partner, with only the fields and records it may see. Give this one partner the right to read them. Give the right an end date, and look now and then at what is really used. Treat the shared tables as a product with a fixed form, because the partner builds on them; see [[Data Contract]].

## Architecture

```text
Own tables → view for this partner → right to read (until a date) → partner queries it
```

## Advantages

- The partner sees the present data, usually without a copy and without deliveries that can fail.
- You can end the access at once.

## Disadvantages

- Both sides need technology that supports it.
- Somebody pays for the queries, and that has to be agreed.

## Risks

- The partner can still save what it has read. Ending the access does not bring that back.
- A new column in the table becomes visible to the partner without anyone deciding so. Name each shared column in the view, and never share "everything".
- A partner in another region or another cloud may get a copy after all, which can run behind. Check whether the data may go there; see [[GDPR]] for personal data.

## When to Use

- Large sets for analysis, regularly, between platforms that fit together.

## When Not to Use

- The partner cannot read shared tables → [[File Exchange]].
- The partner may not see separate records → [[Data Clean Room]].

## Alternatives

[[File Exchange]]; [[Data Clean Room]].

## Examples

- A supplier reads yesterday's sales of its own products in the tables of a supermarket.

## Related Decisions

- [[Select Data Sharing Between Organisations]]
