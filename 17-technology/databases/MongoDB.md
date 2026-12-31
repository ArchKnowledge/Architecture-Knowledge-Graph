---
id: DA-TEC-0005
type: technology
title: MongoDB
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "MongoDB, What is MongoDB?, https://www.mongodb.com/docs/manual/introduction/"
  - "MongoDB, Software Lifecycle Schedules, https://www.mongodb.com/legal/support-policy/lifecycles"
  - "MongoDB documentation, Documents, https://www.mongodb.com/docs/manual/core/document/"
  - "MongoDB manual, Schema Validation, https://www.mongodb.com/docs/manual/core/schema-validation/"
  - "MongoDB, Server Side Public License FAQ, https://www.mongodb.com/legal/licensing/server-side-public-license/faq"
evidence:
  - {type: source-check, ref: "MongoDB manual, introduction", date: 2026-12-24, note: "Grade A for the product itself. Supports: documents with a flexible structure, transactions over several documents, copies for availability and spreading over servers. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB, Software Lifecycle Schedules", date: 2026-12-24, note: "Grade A. Supports: the end date per version of MongoDB Server. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB, Documents", date: 2026-12-24, note: "Grade A for the product itself. Supports: a document is the basic unit of data, and is structured like the objects in the application. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB manual, Schema Validation", date: 2026-12-31, note: "Grade A for the product itself. Supports: documents need not have the same fields by default, and rules for types and values can be set. Checked by an AI assistant."}
  - {type: source-check, ref: "MongoDB, Server Side Public License FAQ", date: 2026-12-31, note: "Grade A for the product itself. Supports: this licence holds for versions since October 2018, and the Open Source Initiative has not approved it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Document database that stores each item as a JSON-like document with a flexible structure.
vendor: MongoDB
technology_version: MongoDB 9.0 (September 2026)
lifecycle_status: mature
support_ends:
- {version: MongoDB 7.0, date: 2027-08-31}
- {version: MongoDB 8.0, date: 2029-10-31}
- {version: MongoDB 9.0, date: 2031-10-31}
implements:
- '[[Document Model]]'
- '[[Document Database]]'
---

# MongoDB

## Purpose

Store items that differ from each other, without changing a table for each new property.

## Capabilities

- Keeps what belongs together in one document.
- Documents may contain other documents and lists.
- Transactions over several documents.
- Copies on several servers, and spreading of large sets.

## Limitations

- The structure is free by default. You can set rules that the database checks, but you have to write them yourself.
- Its licence, the Server Side Public License, is not recognised as open source by the Open Source Initiative. Read it before you offer the database to others as a service.
- Versions between the main ones have a shorter life; check the schedule before you choose one.

## Architecture Role

Main database for items with a varying structure.

## Applicable Patterns

[[Document Model]], [[Document Database]]

## Alternatives

A JSON column in a [[Relational Database]]; other document databases.

## Integration

Libraries for many languages; also offered as a service in the cloud.

## Verification Notes

An example of the pattern, not a recommendation.
