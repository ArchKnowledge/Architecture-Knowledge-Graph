---
id: DA-TEC-0024
type: technology
title: Ceph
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
updated: 2026-12-31
sources:
  - "Ceph documentation, Ceph Object Gateway, https://docs.ceph.com/en/latest/radosgw/"
evidence:
  - {type: source-check, ref: "Ceph, Object Gateway", date: 2026-12-24, note: "Grade A for the product itself. Supports: storage of objects on your own servers, with an interface that works like a large part of Amazon S3. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/258", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source storage system that offers object storage on your own servers.
vendor: Ceph project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Object Storage]]'
---

# Ceph

## Purpose

Keep large files outside a cloud, in the same way as in one.

## Capabilities

- Stores and returns objects over the web.
- Understands a large part of the interface of Amazon S3.

## Limitations

- Runs on several servers, and needs people who know it.
- Not every function of Amazon S3 is there.

## Architecture Role

Storage for files, archives and a data lake in an [[Own Data Centre]].

## Applicable Patterns

[[Object Storage]]

## Alternatives

The object storage of a cloud supplier.

## Integration

Most programs that can use Amazon S3 can use it.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
