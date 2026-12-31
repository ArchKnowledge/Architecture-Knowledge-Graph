---
id: DA-TEC-0025
type: technology
title: Delta Sharing
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Delta Sharing, https://delta.io/sharing/"
  - "Databricks documentation, What is OpenSharing?, https://docs.databricks.com/aws/en/delta-sharing/"
evidence:
  - {type: source-check, ref: "Delta Sharing, introduction and key features", date: 2026-12-24, note: "Grade A for the product itself. Supports: an open protocol to share live data with other organisations without a copy to another system, readable from several programs. Checked by an AI assistant."}
  - {type: source-check, ref: "Databricks documentation, What is OpenSharing?, page dated 2026-12-23", date: 2026-12-31, note: "Grade A for Databricks. Supports: OpenSharing is an open protocol for sharing data, and an open-source project for sharing Delta tables from other platforms. The page of the Delta Lake project still used the name Delta Sharing on this day. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Open protocol for giving other organisations access to live tables.
aliases:
- OpenSharing
vendor: Delta Lake project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Live Data Share]]'
---

# Delta Sharing

## Purpose

Share tables with others who use another platform. Databricks, which developed the protocol, now calls it OpenSharing.

## Capabilities

- Gives access to live data, without a copy to another system first.
- The receiver can read it from Python, Spark and other programs.

## Limitations

- Made for tables in Delta Lake.
- Rules about what the receiver may do still belong in a contract.

## Architecture Role

Way out of a platform, for partners.

## Applicable Patterns

[[Live Data Share]]

## Alternatives

Sharing functions within one platform; [[File Exchange]].

## Integration

The receiver gets a file with access data. Protect it like a password.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
