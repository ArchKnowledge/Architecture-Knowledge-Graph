---
id: DA-PAT-0018
type: pattern
title: Data Lake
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
version: 0.1.0
created: 2026-12-23
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-22
sources:
  - "Hai, Koutras, Quix & Jarke, Data Lakes: A Survey of Functions and Systems, 2023, https://arxiv.org/abs/2106.09592"
  - "Nargesian et al., Data Lake Management: Challenges and Opportunities, PVLDB 12(12), 2019, https://doi.org/10.14778/3352063.3352116"
evidence:
  - {type: source-check, ref: "Hai et al. 2023, section 1", date: 2026-12-23, note: "Grade B. Supports: raw data from different sources in its original format, structure needed only when the data is read, and the risk of a data swamp without metadata management and governance. Checked by an AI assistant."}
  - {type: source-check, ref: "Nargesian et al. 2019, section 1", date: 2026-12-23, note: "Grade B. Supports: a lake separates producers from consumers, suits experiments, and mostly feeds cleaned data into a warehouse or other database. Checked by an AI assistant."}
summary: Store raw data of any kind in its original format on low-cost storage, and give it structure only when it is read.
realizes:
- '[[Data Platform]]'
depends-on:
- '[[Metadata Harvesting]]'
---

# Data Lake

## Problem

Data arrives in many forms, and not every future use is known. Modeling all of it first is slow, and leaving it in the sources makes it unavailable.

## Context

Data science, experiments, sensor data, documents and other data that does not come in tables.

## Forces

- Storing quickly vs. knowing what the data means.
- Freedom for each team vs. shared quality and access rules.

## Solution

Store data as received on low-cost storage, in open file formats where possible. Record where it came from, who owns it and what it contains. Users give it structure when they read it. Data for reports is cleaned and loaded into tables elsewhere.

## Architecture

```text
Sources → files as received + catalog (origin, owner, meaning) → data science, experiments
                                                             └─→ cleaned data → warehouse or lakehouse tables
```

## Advantages

- Any kind of data, at low storage cost.
- Producers and users of the data do not have to wait for each other.
- Many tools can read the files directly.

## Disadvantages

- Quality and structure become the problem of everyone who reads the data.
- Plain files have no transactions, so a reader can see a half-finished load.

## Risks

- Without metadata and ownership it becomes a [[Data Swamp]].
- Personal data ends up in raw files that nobody checks or deletes.

## When to Use

- Exploration and machine learning on raw data, without reports that need trusted figures.
- As the first store in front of a warehouse.

## When Not to Use

- As the direct source for management or regulatory reports → [[Data Warehouse]] or [[Data Lakehouse]].

## Alternatives

[[Data Lakehouse]], [[Data Warehouse]].

## Examples

- A manufacturer keeps raw sensor files from its machines to develop failure predictions.

## Related Decisions

- [[Select Data Platform Architecture]]
