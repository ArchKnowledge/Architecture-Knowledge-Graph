---
id: DA-TEC-0004
type: technology
title: PostgreSQL
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "PostgreSQL, About, https://www.postgresql.org/about/"
  - "PostgreSQL, Versioning Policy, https://www.postgresql.org/support/versioning/"
  - "PostgreSQL documentation, UUID functions, CREATE SEQUENCE and Database roles, https://www.postgresql.org/docs/current/functions-uuid.html"
evidence:
  - {type: source-check, ref: "PostgreSQL, About", date: 2026-12-24, note: "Grade A for the product itself. Supports: open source, relational, transactions, extensions and close to the SQL standard. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, Versioning Policy", date: 2026-12-24, note: "Grade A. Supports: a new major version about once a year, five years of support, and the end date per version. Checked by an AI assistant."}
  - {type: source-check, ref: "PostgreSQL, UUID functions, CREATE SEQUENCE, Database roles", date: 2026-12-24, note: "Grade A for the product itself. Supports: numbers from a sequence, UUIDs of version 7 in order of time, and rights through roles that can be members of other roles. Checked by an AI assistant."}
summary: Open-source relational database that follows the SQL standard closely and can be extended.
vendor: PostgreSQL Global Development Group (open source)
technology_version: PostgreSQL 19 (November 2026)
lifecycle_status: mature
support_ends:
- {version: PostgreSQL 15, date: 2027-11-11}
- {version: PostgreSQL 16, date: 2028-11-09}
- {version: PostgreSQL 17, date: 2029-11-08}
- {version: PostgreSQL 18, date: 2030-11-14}
- {version: PostgreSQL 19, date: 2031-11-19}
implements:
- '[[Sequence Number]]'
- '[[Time-Ordered UUID]]'
- '[[Role-Based Access Control]]'
- '[[Relational Database]]'
aliases:
- Postgres
---

# PostgreSQL

## Purpose

Keep the data of an application in tables, with rules that the database guards.

## Capabilities

- Makes numbers in sequence, and identifiers in order of time (`uuidv7`, from version 18).
- Gives rights to roles, and roles to users.
- Follows at least 170 of the 177 required features of the SQL:2023 core, according to the project.
- Transactions: changes that belong together succeed or fail together.
- Can be extended, for example with PostGIS for maps.

## Limitations

- A new major version needs a planned upgrade of the data, at least every five years.
- One server takes all changes, unless you add other software.*

## Architecture Role

Main database of an application.

## Applicable Patterns

[[Sequence Number]], [[Time-Ordered UUID]], [[Role-Based Access Control]], [[Relational Database]]

## Alternatives

Other relational databases, open source or from a supplier.

## Integration

Nearly every language and reporting tool can use it.*

## Verification Notes

An example of the pattern, not a recommendation. The limitations marked with * come from general knowledge and were not checked.
