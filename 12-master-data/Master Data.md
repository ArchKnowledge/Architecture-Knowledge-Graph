---
id: DA-CON-0025
type: concept
title: Master Data
domain: Master Data
layer:
- business
- conceptual
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
maturity: 3
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-23
review_cycle: semiannual
review_date: 2027-03-29
sources:
  - "IBM, What is master data management (MDM)?, https://www.ibm.com/think/topics/master-data-management"
evidence:
  - {type: source-check, ref: "IBM, What is master data management", date: 2026-12-23, note: "Grade B. Supports: core data that describes key business entities such as customers, products and locations, shared by several systems. Does not mention the context for transactions. Checked by an AI assistant."}
definition: The data about core business entities — such as parties, products, locations and assets — that is shared across processes and systems and provides context to transactions.
distinct-from:
- '[[Reference Data]]'
decided-by:
- '[[Select Master Data Hub Style]]'
---

# Master Data

## Definition

Master Data is the data about core business entities — parties, products, locations, assets — that is shared across processes and systems and provides context to transactions.

## Explanation

Master data is characterised by: sharing across many processes, relatively slow change, high impact of errors, and identity problems (the same customer in five systems). Master data management (MDM) addresses identity resolution, consolidation into a [[Golden Record]], distribution, and governance.

The architecture style (registry, consolidation, coexistence, centralized) is selected with [[Master Data Architecture Decision Tree]] and realized by a [[Master Data Hub]].

## Distinctions

- Master data vs [[Reference Data]]: reference data classifies (code lists: country, currency, status); master data describes business entities. Reference data is usually smaller, more stable, and often externally defined. The two are frequently confused; they are linked with `distinct-from`.
- Master data vs **transactional data**: transactions (orders, claims) reference master data.

## Examples

- Customer, supplier, product, employee, site.
