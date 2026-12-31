---
id: DA-EXA-0005
type: example
title: Architecture Check Example
domain: Examples & Case Studies
status: proposed
quality: draft
confidence: medium
epistemic_status: hypothesis
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.4
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.4, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Fictitious worked example of checking the systems, data and flows of a web shop against four architecture rules.
consumes:
- '[[Data Set Names One Owner]]'
- '[[Data Set Names One Source]]'
- '[[Every Copy Comes From the Source]]'
- '[[Personal Data Stays in Approved Systems]]'
---

# Architecture Check Example

## Context

**Fictitious.** A web shop has six systems and four sets of data. It wrote down on one page which data goes where. No real organisation or data is described.

## Illustration

The description is in `23-examples/architecture-check/web-shop.yaml`. Three lines from it:

```yaml
data:
  Customer: {personal: true, owner: Head of Sales, source: Shop}
flows:
- {from: Reporting, to: Newsletter tool, data: [Customer]}
```

This command checks it:

```bash
python 00-system/validation/dakb.py conformance 23-examples/architecture-check/web-shop.yaml
```

The answer:

```text
DA-ARL-0003 Data Set Names One Owner
  ERROR: Stock: `owner` is empty; needed: exactly 1 (line 16)
DA-ARL-0004 Data Set Names One Source
  ERROR: Order: `source` has 2 values (Shop, Warehouse); needed: exactly 1, or `separate_sources: true` if each holds its own part (line 14)
DA-ARL-0005 Every Copy Comes From the Source
  EXCEPTED: Price: the copy in Old price list does not come from the source, Shop. Exception until 2099-12-31, decided by Head of Purchasing: The old list is switched off after the summer sale (line 24)
  ERROR: Price: the copy in Reporting does not come from the source, Shop (line 24)
DA-ARL-0006 Personal Data Stays in Approved Systems
  ERROR: Customer: is in Newsletter tool, where `may_hold_personal_data` is false (line 20)
  UNKNOWN: Order: the description does not say whether `may_hold_personal_data` is true for Parcel service (line 11)
4 rules checked: 4 violations, 1 accepted exceptions, 1 unknown
```

A test compares this answer with the real one after each change. The line is the place to repair it: here the flow that brings customers to the newsletter tool, not the line of the tool itself.

## Lessons

- Customer data reached the newsletter tool through a report. Nobody decided that, and each step looked harmless.
- "Unknown" is useful as well: it shows the next question to ask, here about the parcel service.
- An exception with an end date keeps the list short without hiding anything.
- After the repairs in `web-shop-repaired.yaml`, no finding is left. Two repairs changed a system: reporting gets prices from the shop, and the newsletter tool gets prices instead of customers. The others were decisions that nobody had made yet, such as who owns the stock data.
- The check only knows the flows that somebody wrote down. A file sent by e-mail each month is not in it.
