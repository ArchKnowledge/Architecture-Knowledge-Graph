---
id: DA-TEC-0001
type: technology
title: SQL Server Temporal Tables
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Microsoft, Temporal tables, page dated 2026-08-18, https://learn.microsoft.com/en-us/sql/relational-databases/tables/temporal-tables"
  - "Microsoft Lifecycle, SQL Server 2016, 2017, 2019, 2022 and 2025, https://learn.microsoft.com/en-us/lifecycle/products/sql-server-2016 (and one page per version)"
  - "Microsoft, Manage retention of historical data in system-versioned temporal tables, https://learn.microsoft.com/en-us/sql/relational-databases/tables/manage-retention-of-historical-data-in-system-versioned-temporal-tables"
  - "Microsoft, Changing the schema of a system-versioned temporal table, https://learn.microsoft.com/en-us/sql/relational-databases/tables/changing-the-schema-of-a-system-versioned-temporal-table"
evidence:
  - {type: source-check, ref: "Microsoft, Temporal tables", date: 2026-12-23, note: "Grade A. Supports: a current table and a history table, period columns set by the system, available from SQL Server 2016 and in Azure SQL. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft Lifecycle, five pages", date: 2026-12-23, note: "Grade A. Supports: the end of extended support per version. Extended Security Updates for 2016 run until July 2029. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Manage retention, and Changing the schema of a system-versioned temporal table", date: 2026-12-31, note: "Grade A. Supports: a retention period per table from SQL Server 2017, and the changes for which system versioning has to be off. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Microsoft SQL Server / Azure SQL feature that implements system-versioned (transaction-time) tables with automatic history tables and FOR SYSTEM_TIME queries.
vendor: Microsoft
technology_version: SQL Server 2016 and later (2016 is out of support); Azure SQL
lifecycle_status: mature
support_ends:
- {version: SQL Server 2016, date: 2026-07-14}
- {version: SQL Server 2017, date: 2027-10-12}
- {version: SQL Server 2019, date: 2030-01-08}
- {version: SQL Server 2022, date: 2033-01-11}
- {version: SQL Server 2025, date: 2036-01-06}
implements:
- '[[System-Versioned History Table]]'
constrained-by:
- '[[SQL Standard Temporal Support]]'
---

# SQL Server Temporal Tables

## Purpose

Automatic retention of prior row versions for point-in-time analysis and audit.

## Capabilities

- System-versioned tables with period columns and a linked history table.
- Query clauses `FOR SYSTEM_TIME AS OF | FROM … TO | BETWEEN … AND | CONTAINED IN | ALL`.
- Can delete old versions by itself after a period that you set, from SQL Server 2017 and in Azure SQL.

## Limitations

- Transaction time only; application-time (valid-time) periods from the SQL standard are not provided natively, so a [[Bitemporal Data Model]] needs application-maintained valid time.
- Some changes to the table need system versioning switched off for a moment, such as adding a computed column or an IDENTITY column.

## Architecture Role

Physical implementation of the [[System-Versioned History Table]] pattern for [[Temporal Data Management]].

## Applicable Patterns

[[System-Versioned History Table]]; transaction-time half of [[Bitemporal Data Model]].

## Alternatives

Other DBMSs with system versioning; trigger-based history tables; [[Change Data Capture]] into an archive.

## Integration

History tables can be exposed to analytical platforms via CDC or batch extraction.

## Verification Notes

The dates in `support_ends` are the end of extended support. Extended support for SQL Server 2016 ended on 14 July 2026. Extended Security Updates, a separate offer, run until July 2029. Azure SQL has no end date per version.
