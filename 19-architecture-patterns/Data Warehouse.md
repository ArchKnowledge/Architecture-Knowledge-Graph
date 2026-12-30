---
id: DA-PAT-0017
type: pattern
title: Data Warehouse
domain: Data Platforms
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-23
updated: 2026-12-30
sources:
  - "Chaudhuri & Dayal, An Overview of Data Warehousing and OLAP Technology, ACM SIGMOD Record 26(1), 1997, https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/sigrecord.pdf"
  - "Armbrust, Ghodsi, Xin & Zaharia, Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics, CIDR 2021, https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf"
  - "Snowflake, Apache Iceberg tables, https://docs.snowflake.com/en/user-guide/tables-iceberg"
evidence:
  - {type: source-check, ref: "Chaudhuri & Dayal 1997, section 1", date: 2026-12-23, note: "Grade B. Supports: the definition, consolidation of many sources, history, schemas made for analysis, long load on operational databases avoided, and that an enterprise-wide warehouse takes long to build. Its figures on size and market are from 1997 and are not used. Checked by an AI assistant."}
  - {type: source-check, ref: "Armbrust et al. 2021, sections 1 to 3", date: 2026-12-23, note: "Grade C for this claim, because the authors sell an alternative. Supports: structure is fixed when data is written, and documents, images and machine learning are poorly served. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Snowflake, Apache Iceberg tables", date: 2026-12-30, note: "Grade A for Snowflake. Supports: this warehouse can use tables in an open format, in storage that the customer manages. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/199", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Collect data from several systems into one separate store with a structure designed for reports and analysis, and keep its history.
aliases:
- Enterprise Data Warehouse
- EDW
realizes:
- '[[Data Platform]]'
---

# Data Warehouse

## Problem

Reports need consistent figures from several systems, over time. Operational systems hold only their own current data and slow down when large analyses run on them.

## Context

Management reporting, finance, regulatory reports and other analyses on data in tables.

## Forces

- Agreed structure and trusted figures vs. time to add new data.
- Fast queries for reports vs. freedom to use any tool on the stored data.

## Solution

Load data from the sources into a separate database. Clean it, bring codes and formats in line, keep history, and store it in a structure made for analysis. The structure is fixed when the data is written.

## Architecture

```text
Sources → extract, clean, integrate → warehouse (integrated, historical tables) → marts → reports and analysis
```

## Advantages

- One consistent, historical view across systems.
- Good performance for reports, without load on operational systems.
- Transactions, access control and data checks are part of the database.

## Disadvantages

- New data needs modeling before it can be used.
- Documents, images and sensor files fit poorly.
- Machine learning tools often need an export of the data.

## Risks

- An enterprise-wide warehouse takes years when every subject must be agreed first. Separate marts are faster, but are hard to integrate later.
- Data is often stored in the format of one product, which makes a later move expensive. Some warehouses can also work with tables in an open format. Ask which features you then lose.

## When to Use

- Data comes in tables and the main use is reports and analysis with SQL.
- Figures must be consistent and traceable.

## When Not to Use

- Much of the data is not in tables, or several engines must read the same stored data → [[Data Lakehouse]].
- A few small, current questions across systems → [[Data Virtualization]].

## Alternatives

[[Data Lakehouse]], [[Data Lake]], [[Data Virtualization]].

## Examples

- An insurer reports premiums and claims per quarter from four administration systems.

## Related Decisions

- [[Select Data Platform Architecture]]
- [[Select Historical Data Strategy]]
