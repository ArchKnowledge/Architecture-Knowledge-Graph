---
id: DA-TEC-0010
type: technology
title: Apache Kafka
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
updated: 2026-12-31
sources:
  - "Apache Kafka, Introduction, https://kafka.apache.org/intro"
evidence:
  - {type: source-check, ref: "Apache Kafka, Introduction", date: 2026-12-24, note: "Grade A for the product itself. Supports: publishing, saving and processing of events; events stay after reading for a set time; order is kept per partition; copies on several servers. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source platform on which systems publish events, and others read them at their own pace.
vendor: Apache Software Foundation (open source)
technology_version: not pinned
lifecycle_status: mature
implements:
- '[[Event-Driven Integration]]'
aliases:
- Kafka
---

# Apache Kafka

## Purpose

Let many systems react to the same events, also later.

## Capabilities

- Events stay after they are read, for as long as you choose.
- Any number of systems can read the same events.
- Events with the same key keep their order.

## Limitations

- Order is only certain within one part of a topic, so the choice of the key matters.
- It needs people who can run it, or a supplier who does.*

## Architecture Role

Shared log of events between systems.

## Applicable Patterns

[[Event-Driven Integration]], [[Change Data Capture]], [[Stream Processing]]

## Alternatives

[[Message Queue]] when one receiver handles each message; services of cloud suppliers.

## Integration

[[Debezium]] can publish the changes of a database to it.

## Verification Notes

An example of the pattern, not a recommendation. The limitations marked with * come from general knowledge and were not checked. Versions and support dates were not looked up.
