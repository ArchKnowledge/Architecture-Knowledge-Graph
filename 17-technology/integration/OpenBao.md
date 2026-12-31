---
id: DA-TEC-0023
type: technology
title: OpenBao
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
  - "OpenBao documentation, Transit secrets engine, https://openbao.org/docs/secrets/transit/"
evidence:
  - {type: source-check, ref: "OpenBao, Transit secrets engine", date: 2026-12-24, note: "Grade A for the product itself. Supports: encryption as a service: the application sends a value, gets it back encrypted, and stores it in its own database. OpenBao does not keep the data. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/260", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Open-source service that keeps keys and encrypts values for applications.
vendor: OpenBao project (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Encryption Before Storing]]'
---

# OpenBao

## Purpose

Let applications encrypt sensitive values without handling keys themselves.

## Capabilities

- Encrypts and decrypts values on request.
- Keeps the keys, and not the data.

## Limitations

- When the service is down, the application cannot read the values.
- You have to run and protect it yourself.

## Architecture Role

Service between an application and its database.

## Applicable Patterns

[[Encryption Before Storing]]

## Alternatives

The key service of a cloud supplier.

## Integration

Applications call it over a web interface.

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
