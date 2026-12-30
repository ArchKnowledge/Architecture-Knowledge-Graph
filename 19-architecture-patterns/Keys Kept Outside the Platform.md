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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-30
sources:
  - "Google Cloud, Cloud External Key Manager, https://cloud.google.com/kms/docs/ekm"
  - "Microsoft, Data encryption models in Microsoft Azure, https://learn.microsoft.com/en-us/azure/security/fundamentals/encryption-models"
  - "Amazon Web Services, External key stores, https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html"
  - "EDPB, Recommendations 01/2020 on supplementary measures, version 2.0, 2021, https://www.edpb.europa.eu/system/files/2021-06/edpb_recommendations_202001vo.2.0_supplementarymeasurestransferstools_en.pdf"
evidence:
  - {type: source-check, ref: "Google Cloud, External Key Manager, considerations", date: 2026-12-24, note: "Grade A for this platform. Supports: keys stay with an outside partner; the platform cannot guarantee that they are available, and cannot get data back when they are lost; the connection can make things slower or fail. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Data encryption models", date: 2026-12-24, note: "Grade A for this platform. Supports: keys on hardware of the customer are complex to set up and work with a limited number of services. Checked by an AI assistant."}
  - {type: source-check, ref: "Google Cloud, Cloud External Key Manager, on reasons for access", date: 2026-12-30, note: "Grade A for this platform. Supports: each request can carry a reason, and the key system can refuse reasons that were not agreed. Checked by an AI assistant."}
  - {type: source-check, ref: "Amazon Web Services, External key stores", date: 2026-12-30, note: "Grade A for this platform. Supports: for most customers the risks for availability and speed exceed the benefits. Checked by an AI assistant."}
  - {type: source-check, ref: "EDPB, Recommendations 01/2020, use case 6", date: 2026-12-30, note: "Grade B, about personal data that goes to countries outside the EU whose laws give the government too much access. Supports: when the supplier needs readable data, no effective technical measure is known. Written in 2021. Applying it to keys kept outside the platform is our own conclusion. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/211", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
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

Keep the main key in your own hardware, or with a partner. The platform asks for each use, and you can refuse. If the platform can give a reason for each use, allow only the reasons that you agreed to. Run the key system in at least two places. Decide beforehand how long the application may continue when the key system does not answer.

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
- For most organisations, the chance of failures and delays weighs more than the benefit. A large cloud supplier says this about its own service.
- It does not always solve the problem of a foreign government that demands access. When the supplier has to read the data to process it, a key elsewhere may not be enough. Ask a lawyer.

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
