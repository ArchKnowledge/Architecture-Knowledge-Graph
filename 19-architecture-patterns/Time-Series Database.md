---
id: DA-PAT-0131
type: pattern
title: Time-Series Database
domain: Data Platforms
layer:
- physical
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-30
updated: 2026-12-30
sources:
  - "PostgreSQL, Table Partitioning, https://www.postgresql.org/docs/current/ddl-partitioning.html"
  - "InfluxData, InfluxDB 3 Core documentation, https://docs.influxdata.com/influxdb3/core/"
  - "Tiger Data, Hypertables, https://docs.tigerdata.com/use-timescale/latest/hypertables/"
evidence:
  - {type: source-check, ref: "PostgreSQL, table partitioning, overview", date: 2026-12-30, note: "Grade A for PostgreSQL. Supports the alternative: a table split into parts makes some queries much faster, and removing a part is far faster than deleting its rows. Checked by an AI assistant."}
  - {type: source-check, ref: "InfluxData, InfluxDB 3 Core", date: 2026-12-30, note: "Grade C, a supplier about its own product. Supports: a database that is made to take in and store time series, for example from sensors, and to answer quickly. Checked by an AI assistant."}
  - {type: source-check, ref: "Tiger Data, Hypertables", date: 2026-12-30, note: "Grade C, a supplier about its own product. Supports the alternative: an extension of PostgreSQL that splits tables by time, so a query reads only the parts it needs. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/201", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Use a database that is made for very many measurements with a time, such as from sensors.
aliases:
- Time Series Store
- Sensor Data Store
realizes:
- '[[Data Store]]'
no_example_product: No product was checked for this pattern yet.
---

# Time-Series Database

## Problem

Thousands of sensors send a value every second. The table grows by millions of rows a day, and old rows have to go.

## Context

Measurements: a time, a source and some values. New rows come in all the time, and are hardly ever changed. Questions are about periods and averages.

## Forces

- Speed for one kind of data vs. one more product to look after.

## Solution

Store the measurements in a database that is made for them. Agree how long you keep each level of detail: for example every second for a month, and averages per hour for years. Keep what you know about the sensors in the relational database.

## Architecture

```text
Sensors → time-series database: detail for a month → averages per hour for years
Relational database: what each sensor is and where it hangs
```

## Advantages

- Takes in very many measurements, and answers questions about periods quickly.
- Old data moves or goes by a rule.

## Disadvantages

- One more product to look after.
- Weak at other questions, and at changing single rows.

## Risks

- Averages replace the detail, and later somebody needs the detail.

## When to Use

- A test shows that a relational database, with tables split by period, cannot keep up.

## When Not to Use

- There are few measurements → [[Relational Database]], with tables split by period.
- Events of a business process, such as orders.

## Alternatives

[[Relational Database]] with tables split by period, or an extension for time series. [[Column-Oriented Database]] for large analyses afterwards.

## Examples

- A water company stores the pressure in its pipes every second, and keeps averages per hour for ten years.

## Related Decisions

- [[Select Data Store]]
