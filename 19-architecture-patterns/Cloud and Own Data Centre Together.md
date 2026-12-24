---
id: DA-PAT-0118
type: pattern
title: Cloud and Own Data Centre Together
domain: Data Platforms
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
  - "UK Government, Creating and implementing a cloud hosting strategy, https://www.gov.uk/guidance/creating-and-implementing-a-cloud-hosting-strategy"
  - "UK Government, Government Cloud First policy, https://www.gov.uk/guidance/government-cloud-first-policy"
evidence:
  - {type: source-check, ref: "GOV.UK, Creating a cloud hosting strategy", date: 2026-12-24, note: "Grade B, a government about its own organisations. Supports: cloud and own systems that are loose from each other are not a strategy; a plan has to describe on purpose what runs where. Checked by an AI assistant."}
  - {type: source-check, ref: "GOV.UK, Government Cloud First policy", date: 2026-12-24, note: "Grade B, a government about its own organisations. Supports: avoid single points of failure, also between the cloud and your own location. Checked by an AI assistant."}
summary: Run some applications in the cloud and others in your own data centre, with a planned connection between them.
realizes:
- '[[Data Platform]]'
aliases:
- Hybrid Cloud
- Hybrid Hosting
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
---

# Cloud and Own Data Centre Together

## Problem

New applications belong in the cloud, but they need data from systems that will stay where they are.

## Context

Older systems that cannot move yet, or parts that have to stay close.

## Forces

- Use the best place for each part vs. pay for two worlds and the bridge between them.

## Solution

Write down for each application where it runs, why, and until when. Keep applications that talk to each other all the time on the same side. Send data over the connection in batches or messages, so that a short failure does no harm. Use one way of logging in and watching for both sides. Set a date to look at the division again.

## Architecture

```text
cloud: [ new applications ] ══ two connections, messages ══ own data centre: [ old core system ]
```

## Advantages

- You can move step by step.
- Each part is in a place that suits it.

## Disadvantages

- Two sets of knowledge, tools and bills.
- Data travels, which takes time and often costs money.

## Risks

- The temporary situation lasts for ten years.
- When the connection fails, both sides stand still.

## When to Use

- The application needs a system that stays in your own data centre.

## When Not to Use

- Nobody decided it, and it just happened. Make a plan first.

## Alternatives

Keep the application beside the old system until both can move.

## Examples

- An insurer builds its customer portal in the cloud, and receives the policies each night from the old system.

## Related Decisions

- [[Select Cloud or Own Data Centre]]
