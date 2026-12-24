---
id: DA-PAT-0117
type: pattern
title: Own Data Centre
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
  - "David Heinemeier Hansson, Why we're leaving the cloud, https://world.hey.com/dhh/why-we-re-leaving-the-cloud-654b47e0"
  - "UK National Cyber Security Centre, Cloud security shared responsibility model, https://www.ncsc.gov.uk/collection/cloud/understanding-cloud-services/cloud-security-shared-responsibility-model"
evidence:
  - {type: source-check, ref: "Hansson, Why we're leaving the cloud", date: 2026-12-24, note: "Grade C, the experience and opinion of one company. Supports: with a steady load, renting cost this company much more than owning, and the cloud did not make its operations team smaller. It also says that the cloud suits a small start and a very irregular load. Checked by an AI assistant."}
  - {type: source-check, ref: "NCSC, Shared responsibility model", date: 2026-12-24, note: "Grade B, a government agency. Supports: in your own data centre, you are fully responsible for security. Checked by an AI assistant."}
summary: Run the application on your own equipment, in your own building or a rented room, with your own people.
realizes:
- '[[Data Platform]]'
aliases:
- On-Premises
- Private Data Centre
no_example_product: It is a choice of place or supplier. Naming one would be advertising.
---

# Own Data Centre

## Problem

The application must stay close, or runs so steadily and heavily that renting is a waste.

## Context

An organisation with people who can run equipment, for years.

## Forces

- Full control vs. full responsibility.

## Solution

Buy equipment for the expected load, with reserve for failure. Use a second place for backups. Automate setting up and updating servers in the same way as in a cloud. Reserve money for replacing equipment every few years. Make sure that at least three people can do each task.

## Architecture

```text
your part: application, data, servers, network, building, power, security
second place: backup and emergency
```

## Advantages

- Short distance to machines and people on the spot.
- Low costs for a steady and heavy load, when you do it well.

## Disadvantages

- Everything is your own task, day and night.
- Buying beforehand for a load that you have to guess.

## Risks

- Updates are postponed because nobody has time.
- The one person who knows everything leaves.

## When to Use

- A physical reason, a rule, or a complete calculation points to it, and the people are there.

## When Not to Use

- Out of habit → [[Public Cloud with Managed Services]].

## Alternatives

[[Servers Run by a Hosting Partner]].

## Examples

- A factory controls its machines from a room beside the hall, so that production goes on when the internet fails.

## Related Decisions

- [[Select Cloud or Own Data Centre]]
