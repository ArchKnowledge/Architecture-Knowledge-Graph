---
id: DA-TEC-0011
type: technology
title: RabbitMQ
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
  - "RabbitMQ, Queues, https://www.rabbitmq.com/docs/queues"
  - "RabbitMQ, Release Information, https://www.rabbitmq.com/release-information"
evidence:
  - {type: source-check, ref: "RabbitMQ, Queues", date: 2026-12-24, note: "Grade A for the product itself. Supports: messages in order, confirmation by the receiver, limits on length and age, and copies of a queue. Repeated delivery can change the order. Checked by an AI assistant."}
  - {type: source-check, ref: "RabbitMQ, Release Information", date: 2026-12-24, note: "Grade A. Supports: the end dates per version. The page calls the dates of paid support indicative. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source message broker that keeps messages in queues until a receiver has handled them.
vendor: Broadcom and community (open source)
technology_version: RabbitMQ 4.4 (October 2026)
lifecycle_status: mature
support_ends:
- {version: RabbitMQ 4.3 with paid support, date: 2028-04-30}
- {version: RabbitMQ 4.4 with paid support, date: 2028-10-31}
- {version: RabbitMQ 4.2 with paid support, date: 2030-06-30}
implements:
- '[[Message Queue]]'
---

# RabbitMQ

## Purpose

Let a sender go on while a receiver works through the messages.

## Capabilities

- The receiver confirms a message when the work is done.
- Queues can be copied to several servers.
- Limits on the length of a queue and the age of a message.

## Limitations

- Free support for a version is short: 4.4 gets it until 31 July 2027. Plan to upgrade about twice a year, or pay for longer support.
- A message that is delivered again can arrive in another order, or twice; see [[Idempotent Receiver]].

## Architecture Role

Queue between two systems.

## Applicable Patterns

[[Message Queue]], [[Asynchronous Request and Reply]]

## Alternatives

[[Apache Kafka]] when several systems need the same events; queues of cloud suppliers.

## Integration

Supports several open protocols, among them AMQP and MQTT.

## Verification Notes

An example of the pattern, not a recommendation. The end dates above are for paid support, and the supplier calls them indicative.
