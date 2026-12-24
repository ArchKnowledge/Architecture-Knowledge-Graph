---
id: DA-PAT-0063
type: pattern
title: Versions Side by Side
domain: Data Integration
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
version: 0.1.1
created: 2026-12-24
updated: 2026-12-24
sources:
  - "Google, AIP-185 API versioning, https://google.aip.dev/185"
  - "Microsoft, Web API design best practices, Azure Architecture Center, page dated 2025-03-27, https://learn.microsoft.com/en-us/azure/architecture/best-practices/api-design"
  - "IETF, RFC 9745, The Deprecation HTTP Response Header Field, 2025, https://www.rfc-editor.org/rfc/rfc9745.html"
  - "IETF, RFC 8594, The Sunset HTTP Header Field, 2019, https://www.rfc-editor.org/rfc/rfc8594.html"
evidence:
  - {type: source-check, ref: "Google, AIP-185", date: 2026-12-24, note: "Grade C, a company about its own rules. Supports: a number for each breaking version, versions that work at the same time, and a well announced period before the old one stops. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Web API design, section on versioning", date: 2026-12-24, note: "Grade C, a supplier. Supports: old addresses keep working in their original form, and supporting many versions becomes hard to manage. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 9745", date: 2026-12-24, note: "Grade A for HTTP. Supports: a standard way to tell programs that something is being phased out. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 8594", date: 2026-12-24, note: "Grade A for HTTP. Supports: a standard way to tell programs from when something will probably stop working. Checked by an AI assistant."}
summary: Publish a breaking change as a new version with its own number, and keep the old version working until an announced date.
realizes:
- '[[Compatible Change]]'
mitigates:
- '[[Unannounced Breaking Change]]'
aliases:
- API Versioning
- Major Version
- Dataset Versioning
no_example_product: It is an agreement between systems or teams, and works with any product.
---

# Versions Side by Side

## Problem

A change breaks existing users, and you do not know them all or cannot make them move.

## Context

Interfaces and data sets for other organisations, or for many teams.

## Forces

- Certainty for users vs. the cost of keeping old versions alive.

## Solution

Give the new form its own version and its own place, such as `/v2/` or `orders_v2`. The old version stays exactly as it was. Say from the start how long you support a version. Announce the end on every channel you have, also in the answers to programs. Limit how many versions live at the same time.

## Architecture

```text
v1 ─── supported ─── announced: stops on 1 July ───|
v2          ─── supported ──────────────────────────────
```

## Advantages

- Nobody is forced to change today.
- It is always clear which form somebody uses.

## Disadvantages

- Every version needs repairs, tests and security updates.

## Risks

- Nobody dares to switch off an old version.
- A new version for each small change tires the users.

## When to Use

- Breaking changes for users that you do not know or cannot direct.

## When Not to Use

- The change is compatible → [[Compatible Changes Only]].

## Alternatives

[[Parallel Change]] inside one version, when you know the users.

## Examples

- A government service offers version 2 of its address data, and keeps version 1 running for two more years.

## Related Decisions

- [[Select Schema Change Policy]]
