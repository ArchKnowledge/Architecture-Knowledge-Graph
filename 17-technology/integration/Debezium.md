---
id: DA-TEC-0003
type: technology
title: Debezium
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "Debezium documentation, Features, https://debezium.io/documentation/reference/stable/features.html"
  - "Debezium documentation, Architecture, https://debezium.io/documentation/reference/stable/architecture.html"
evidence:
  - {type: source-check, ref: "Debezium documentation, Features", date: 2026-12-23, note: "Grade A. Supports: connectors for Kafka Connect that read the log, capture deletes and can start with a snapshot. Checked by an AI assistant."}
  - {type: source-check, ref: "Debezium documentation, Architecture", date: 2026-12-23, note: "Grade A. Supports: Debezium Server is a ready-to-use application that sends changes to other messaging systems. The limitations in this object were not checked. Checked by an AI assistant."}
summary: Open-source, log-based change data capture platform, commonly deployed on Kafka Connect, emitting row-level change events from databases.
vendor: Open source (Red Hat-sponsored community)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Change Data Capture]]'
---

# Debezium

## Purpose

Capture database changes from transaction logs and publish them as event streams.

## Capabilities

- Connectors for several relational and document databases.
- Initial snapshots followed by streaming changes, including deletes.
- Deployable as Kafka Connect connectors or as a standalone server for other sinks.

## Limitations

- Emits physical row changes; business meaning must be added downstream or via a [[Data Contract]].
- Dependent on source log configuration and retention.

## Architecture Role

Technical implementation of [[Change Data Capture]] in [[Data Integration]].

## Applicable Patterns

[[Change Data Capture]], synchronisation within [[Phased Data Migration]].

## Alternatives

Vendor CDC tools; database-native replication.

## Integration

Typically: source DB → Debezium → Kafka topics → sink connectors / stream processing → platform.

## Verification Notes

Supported connectors and deployment modes to be verified per version.
