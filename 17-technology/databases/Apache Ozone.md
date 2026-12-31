---
id: DA-TEC-0036
type: technology
title: Apache Ozone
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-26
updated: 2026-12-31
sources:
  - "Apache Ozone, home page, https://ozone.apache.org/"
  - "Apache Ozone documentation, Overview, https://ozone.apache.org/docs/"
evidence:
  - {type: source-check, ref: "Apache Ozone, home page", date: 2026-12-26, note: "Grade A for the product itself. Supports: storage for data lakes for analysis, used by programs such as Spark, Flink, Trino and Iceberg. Checked by an AI assistant."}
  - {type: source-check, ref: "Apache Ozone, Overview", date: 2026-12-26, note: "Grade A for the product itself. Supports: storage of objects over many machines, up to billions of objects, with several copies or error correction, and access with the S3 protocol. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source storage for very many files, made for data lakes and analysis.
vendor: Apache Software Foundation (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Data Lake]]'
---

# Apache Ozone

## Purpose

Keep raw data of any kind on your own machines, for later analysis.

## Capabilities

- Stores small and large files, up to billions.
- Is read by the usual tools for analysis.
- Keeps data safe with copies or with error correction.

## Limitations

- It is only the storage. Owner, meaning and origin of the files have to be recorded elsewhere.
- Runs on many machines that you have to manage yourself.

## Architecture Role

Storage layer of a data platform.

## Applicable Patterns

[[Data Lake]]

## Alternatives

[[Object Storage]] of a cloud supplier; [[Ceph]].

## Integration

Programs use the S3 protocol or the file system of Hadoop.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
