---
id: DA-PAT-0047
type: pattern
title: Time-Ordered UUID
domain: Data Modeling
layer:
- logical
- physical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "IETF, RFC 9562, Universally Unique IDentifiers (UUIDs), 2024, https://www.rfc-editor.org/rfc/rfc9562"
evidence:
  - {type: source-check, ref: "IETF, RFC 9562", date: 2026-12-23, note: "Grade A. Supports: no central body is needed; version 7 starts with the time, so new values are close together in an index; random versions can be much slower there; do not assume that a UUID is hard to guess. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 9562, sections 6.1 and 6.13", date: 2026-12-30, note: "Grade A. Supports: no guarantee about how close the time in it is to the real time; store it as 128 bits where possible, because text takes 288 bits. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/221", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Let every place create its own identifiers of 128 bits that start with the time, so that they do not clash and stay fast in a database.
realizes:
- '[[Identifier]]'
aliases:
- UUIDv7
- Universally Unique Identifier
- GUID
---

# Time-Ordered UUID

## Problem

Several systems or devices create records at the same time and cannot ask one place for a number.

## Context

Apps that work offline, several databases, and data that is combined later.

## Forces

- Independent of each other vs. long and unreadable.

## Solution

Each place creates a UUID of version 7 itself. The first part is the time, the rest is random. The chance that two are equal is very small. Because new values follow each other, the index of the database stays fast. With a fully random version 4 it can become much slower.

## Architecture

```text
Device A → UUID ┐
Device B → UUID ┼→ one database, no translation
System C → UUID ┘
```

## Advantages

- A record has its identifier before it is stored.
- Data from several sources can be combined without clashes.

## Disadvantages

- 16 bytes, where a number takes 4 or 8. Store it as a UUID and not as text, which takes more than twice the space.
- Nobody can read it out over the phone.

## Risks

- It is treated as a secret. The standard says not to do that: always check who may see the record.
- The time in it is used as the date of the record. The standard does not guarantee that it is right, so keep a separate date field.
- The identifier shows when the record was made. If that must stay hidden, add a [[Separate Public Identifier]].

## When to Use

- Records are created in more than one place.

## When Not to Use

- One database is enough and size matters → [[Sequence Number]].

## Alternatives

[[Sequence Number]].

## Examples

- Inspectors make reports on a tablet without a connection. The reports are sent in later and keep their identifier.

## Related Decisions

- [[Select Identifier Strategy]]
