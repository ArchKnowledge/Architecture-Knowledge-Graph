---
id: DA-TEC-0013
type: technology
title: Apache Spark Structured Streaming
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "Apache Spark, Structured Streaming Programming Guide, version 4.3.0, https://spark.apache.org/docs/latest/streaming/index.html"
  - "Apache Spark, Versioning Policy, https://spark.apache.org/versioning-policy.html"
evidence:
  - {type: source-check, ref: "Apache Spark, Structured Streaming guide", date: 2026-12-24, note: "Grade A for the product itself. Supports: small batches by default, the same code as for a normal batch, and delays from about 100 milliseconds. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Spark, Versioning Policy", date: 2026-12-24, note: "Grade A. Supports: six months of fixes for most versions, and security fixes for 3.5 until November 2027. Checked by an AI assistant."}
summary: Part of Apache Spark that processes a stream as a series of small batches.
vendor: Apache Software Foundation (open source)
technology_version: Spark 4.3
lifecycle_status: mature
implements:
- '[[Micro-Batch Processing]]'
---

# Apache Spark Structured Streaming

## Purpose

Keep data fresh to the minute, with the same way of working as in batches.

## Capabilities

- The same code works for a batch and for a stream.
- Can process each record exactly once from source to result, when it is set up for that.

## Limitations

- Most versions get fixes for only six months.
- Its mode without small batches promises less: a record may be processed twice.

## Architecture Role

Loading and transforming data for analysis.

## Applicable Patterns

[[Micro-Batch Processing]], [[Batch Extract-Transform-Load]]

## Alternatives

[[Apache Flink]] when seconds count.

## Integration

Writes to tables such as [[Apache Iceberg]].*

## Verification Notes

An example of the pattern, not a recommendation. The limitations marked with * come from general knowledge and were not checked.
