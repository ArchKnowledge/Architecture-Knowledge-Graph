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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "Delta Sharing, https://delta.io/sharing/"
evidence:
  - {type: source-check, ref: "Delta Sharing, introduction and key features", date: 2026-12-24, note: "Grade A for the product itself. Supports: an open protocol to share live data with other organisations without a copy to another system, readable from several programs. Checked by an AI assistant."}
summary: Open protocol for giving other organisations access to live tables.
vendor: Delta Lake project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Live Data Share]]'
---

# Delta Sharing

## Purpose

Share tables with others who use another platform.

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
