---
id: DA-PAT-0019
type: pattern
title: Data Lakehouse
domain: Data Platforms
layer:
- logical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-08
sources:
  - "Armbrust, Ghodsi, Xin & Zaharia, Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics, CIDR 2021, https://www.cidrdb.org/cidr2021/papers/cidr2021_paper17.pdf"
  - "Jain et al., Analyzing and Comparing Lakehouse Storage Systems, CIDR 2023, https://www.cidrdb.org/cidr2023/papers/p92-jain.pdf"
evidence:
  - {type: source-check, ref: "Armbrust et al. 2021, sections 1 to 3", date: 2026-12-23, note: "Grade A for the definition, because the authors introduced the pattern in this paper. Grade C for its advantages over a warehouse, because they work for a company that sells it. No archived copy saved yet. Checked by an AI assistant."}
  - {type: source-check, ref: "Jain et al. 2023, sections 1 and 2.1", date: 2026-12-23, note: "Grade B. Supports: transactions within one table but not across tables, and large differences in performance between table formats, both measured in 2022 and 2023. Two of the authors of the pattern's paper also worked on this one. No archived copy saved yet. Checked by an AI assistant."}
summary: Keep data in open file formats on low-cost storage and add a table layer with transactions, versions and indexes, so that reports and machine learning use the same data.
aliases:
- Lakehouse
realizes:
- '[[Data Platform]]'
---

# Data Lakehouse

## Problem

Organisations with both a data lake and a warehouse copy data twice. The copies differ, the warehouse lags behind, and each step can fail.

## Context

Large volumes, data in tables as well as files, and both reports and machine learning on the same data.

## Forces

- One copy for all uses vs. the maturity and speed of a dedicated warehouse.
- Open formats vs. features that work best in one engine.

## Solution

Store the data once, in open file formats on low-cost storage. A table format such as [[Apache Iceberg]] records which files belong to a table and gives transactions, earlier versions and schema checks. SQL engines and machine learning tools read the same files. Structure the content with [[Layered Data Refinement]].

## Architecture

```text
Sources → open files + table layer (transactions, versions, indexes) → SQL engine → reports
                                                                    └→ direct reads → machine learning
```

## Advantages

- One copy of the data for reports and machine learning.
- Several engines can read the same tables; the data is not tied to one product.
- Fewer load steps than a data lake with a separate warehouse.

## Disadvantages

- The platform team has to choose, connect and maintain more parts, such as the table format, the catalog and the engines.
- Many small changes per second are slow, because every write also updates files on the storage.

## Risks

- A load that changes several tables can be visible half-way: in 2023 the common table formats had transactions within one table only. Check the current state of the format you choose.
- Performance differs much between formats and engines. Test with your own queries.

## When to Use

- Reports and machine learning need the same data.
- Several engines must read the data, or it must stay in an open format.

## When Not to Use

- Only modest amounts of data in tables, for reports → [[Data Warehouse]] is simpler.
- One update must change several tables at the same moment.

## Alternatives

[[Data Warehouse]], [[Data Lake]], or both together.

## Examples

- A retailer uses the same sales tables for daily reports and for training a demand forecast.

## Related Decisions

- [[Select Data Platform Architecture]]
