---
id: DA-ADR-0032
type: decision
title: Select Data Sharing Between Organisations
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "GDPR, article 28 Processor, https://gdpr-info.eu/art-28-gdpr/"
evidence:
  - {type: source-check, ref: "GDPR, article 28(3)", date: 2026-12-30, note: "Grade A for the text of the law, read on a site that copies it. Supports: a contract that binds the processor, with the subject, duration, nature and purpose, and deletion or return of the data at the end. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/191", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes."}
summary: Reusable decision record for choosing how another organisation gets data — as a file, through an interface, by reading along, in a clean room or in a data space.
aliases:
- External Data Sharing
- Data Exchange with Partners
decision_status: proposed
decided-by:
- '[[Data Owner]]'
supported-by:
- '[[Data Sharing Decision Tree]]'
decides:
- '[[Data Integration]]'
---

# Select Data Sharing Between Organisations

## Context

A partner, customer, supplier or authority needs data that you have. Once it has left, you control it only as far as the agreement and the technology allow. Decision archetype.

## Problem

How does another organisation get the data it needs, and no more than that?

## Options

1. [[File Exchange]]
2. [[Partner Interface]]
3. [[Live Data Share]]
4. [[Data Clean Room]]
5. [[Data Space]]

First ask whether separate records are needed at all. Often a few totals are enough.

## Evaluation Criteria

Control after delivery; how recent the data is; how easily a partner can join; how little is shown; how much work it is.

## Trade-offs

A file works with everyone, but leaves a complete copy outside. An interface shows little, but has to be available all the time. Reading along is always up to date, but asks for technology that fits. A clean room shows the least, and answers only a few questions.

## Decision

Pending — per partner and purpose. The [[Data Owner]] decides, with the [[Security Architect]], and with a [[Privacy Specialist]] when it is about people.

## Consequences

- Every sharing has a [[Data Sharing Agreement]] and an end date.
- There is a list of who gets which data.
- What is shared has a fixed form; see [[Data Contract]].

## Assumptions

- The data may be shared. For personal data, the [[GDPR]] or other law sets conditions. This record is no legal advice.

## Constraints

- A law or an authority that prescribes the way of delivery.
- Data that may not leave the country.
- A supplier that processes personal data on your behalf: the [[GDPR]] requires a contract for this. It says among other things what the supplier may do, for how long, and that the data is deleted or returned at the end. The technical options stay the same. This is no legal advice.

## Related Architecture

- [[Select Interaction Style Between Systems]]: when it is about an order or a message instead of data.
- [[Select Canonical Model or Direct Mappings]]: the format of the data.
- [[Select Personal Data Protection Technique]]

## Open Questions

- Not covered: selling data, and making it public for everyone.
