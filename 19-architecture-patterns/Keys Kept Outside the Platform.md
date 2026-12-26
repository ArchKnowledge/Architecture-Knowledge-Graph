---
id: DA-PAT-0106
type: pattern
title: Keys Kept Outside the Platform
domain: Data Security & Privacy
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
updated: 2026-12-26
sources:
  - "Google Cloud, Cloud External Key Manager, https://cloud.google.com/kms/docs/ekm"
  - "Microsoft, Data encryption models in Microsoft Azure, https://learn.microsoft.com/en-us/azure/security/fundamentals/encryption-models"
evidence:
  - {type: source-check, ref: "Google Cloud, External Key Manager, considerations", date: 2026-12-24, note: "Grade A for this platform. Supports: keys stay with an outside partner; the platform cannot guarantee that they are available, and cannot get data back when they are lost; the connection can make things slower or fail. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Data encryption models", date: 2026-12-24, note: "Grade A for this platform. Supports: keys on hardware of the customer are complex to set up and work with a limited number of services. Checked by an AI assistant."}
summary: Keep the keys in a system that the platform does not manage, and let the platform ask for each use.
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
realizes:
- '[[Data Protection by Design]]'
aliases:
- External Key Management
- Hold Your Own Key
---

# Keys Kept Outside the Platform

## Problem

A law or contract says that the keys may not be with the supplier who stores the data.

## Context

A cloud platform that can work with keys from outside, and an organisation or partner that can keep a key system running day and night.

## Forces

- Independent of the platform vs. a second system that everything depends on.

## Solution

Keep the main key in your own hardware, or with a partner. The platform asks for each use, and you can refuse. Run the key system in at least two places. Decide beforehand how long the application may continue when the key system does not answer.

## Architecture

```text
application → platform ── may I use the key? ──► key system outside (yes / no, log)
```

## Advantages

- You can stop the access of the platform from outside.
- Keys and data are with different parties.

## Disadvantages

- Slower, more expensive, and not possible with every service.
- During the use, the platform still handles readable data.

## Risks

- When the key system stops, all applications that depend on it stop.
- Nobody else can recover a lost key.

## When to Use

- A written requirement says that keys stay outside the platform.

## When Not to Use

- Only control and a log are needed → [[Own Keys in the Key Service]].

## Alternatives

[[Encryption Before Storing]], when the platform may never see the data.

## Examples

- A government body stores files with a cloud supplier, and the keys with a national partner.

## Related Decisions

- [[Select Encryption Key Management]]
