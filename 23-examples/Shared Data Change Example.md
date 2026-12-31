---
id: DA-EXA-0006
type: example
title: Shared Data Change Example
domain: Examples & Case Studies
status: proposed
quality: draft
confidence: medium
epistemic_status: hypothesis
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.1
created: 2026-12-30
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.1, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Fictitious worked example of finding out what a change to the orders of a web shop breaks, and which systems notice it.
consumes:
- '[[Data Contract]]'
- '[[Compatible Change]]'
- '[[Select Schema Change Policy]]'
---

# Shared Data Change Example

## Context

**Fictitious.** The web shop from [[Architecture Check Example]] wants to change its orders. The team makes four changes at once: it splits the name of the customer, lets the amount include tax, adds the status "returned", and adds an optional delivery window.

## Illustration

Both versions of the [[Data Contract]] are in `23-examples/shared-data-change/`. The [[Data Contract CLI]] compares them. Its result is already in that folder, so you can skip this step:

```bash
pip install datacontract-cli
cd 23-examples/shared-data-change
datacontract breaking orders-v1.odcs.yaml orders-v2.odcs.yaml --no-inline-references --output-format json > orders-changes.json
```

This command, in the main folder, adds which systems get the data and what a person must judge:

```bash
python 00-system/validation/dakb.py impact 23-examples/shared-data-change/orders-changes.json \
  --architecture 23-examples/architecture-check/web-shop.yaml --data Order --system Shop
```

The answer:

```text
Order, changed in Shop
Breaks programs that use it:
  orders.customer_name: removed
  orders.status.enum.returned.value: added 'returned'
A person must judge whether the meaning, or what is allowed with it, changes:
  orders.amount.description: 'Total amount without tax' became 'Total amount with tax'
Safe for programs that ignore what they do not know:
  orders.delivery_window: added
  orders.first_name: added
  orders.last_name: added
Systems that get Order:
  Warehouse
  Reporting
  Parcel service, through Warehouse
Ask each of them which of these fields they use: the description does not say that.
How to go on: Select Schema Change Policy
  python 00-system/validation/dakb.py advise DA-ADR-0025 --fact schema.meaning_changes=unknown --fact schema.users_unaffected=no
2 breaking, 1 to judge, 3 safe; 3 systems get the data
```

A test compares this answer with the real one after each change.

## Lessons

- The amount is the most dangerous change. Every program keeps running, and every total is wrong. The comparison alone calls it harmless.
- The parcel service gets orders through the warehouse. The team of the shop may not know that.
- One change can hold several decisions. The delivery window can go live today; the split name needs a plan. Make them separately.
- The check only knows the flows that somebody wrote down.
