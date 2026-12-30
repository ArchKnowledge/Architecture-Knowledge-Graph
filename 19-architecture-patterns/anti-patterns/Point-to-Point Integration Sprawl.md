---
id: DA-APT-0003
type: anti-pattern
title: Point-to-Point Integration Sprawl
domain: Data Integration
layer:
- logical
- technical
status: proposed
quality: draft
confidence: high
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-30
sources:
  - "Russom, Data Integration Architecture: What It Does, Where It's Going, and Why You Should Care, TDWI, 2008-05-27, https://tdwi.org/articles/2008/05/27/data-integration-architecture-what-it-does-where-its-going-and-why-you-should-care.aspx"
  - "Hohpe & Woolf, Canonical Data Model, Enterprise Integration Patterns, https://www.enterpriseintegrationpatterns.com/patterns/messaging/CanonicalDataModel.html"
  - "Lewis & Fowler, Microservices, 2014, https://martinfowler.com/articles/microservices.html"
evidence:
  - {type: source-check, ref: "Russom 2008, benefits of hub-and-spoke architecture", date: 2026-12-26, note: "Grade C. Supports: interfaces between two systems are mostly unique to that pair and hard to reuse, and connecting 12 systems directly takes 66 of them. Its general formula does not give that number; n × (n−1) / 2 does. Also says that a few direct interfaces can be useful. Checked by an AI assistant."}
  - {type: source-check, ref: "Enterprise Integration Patterns, Canonical Data Model", date: 2026-12-26, note: "Grade C, independent of the first. Supports: six systems that all send to each other need 30 translations, against 12 with a common model. Checked by an AI assistant."}
  - {type: source-check, ref: "Lewis & Fowler, Microservices, smart endpoints and dumb pipes", date: 2026-12-30, note: "Grade C, experts, about separate services. Supports: keep the rules in the applications, and use a simple channel between them. That changes otherwise wait for the team of the hub is our own explanation. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/233", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: Systems are integrated through many individually built point-to-point interfaces, each with its own mapping, semantics and quality handling.
violates:
- '[[Each Data Element Has an Authoritative Source]]'
mitigated-by:
- '[[Master Data Hub]]'
---

# Point-to-Point Integration Sprawl

## Problem

Every new need creates another direct interface; the number of connections grows towards n × (n−1) / 2, and the number of translations towards n × (n−1) when data flows both ways. Twelve systems can need 66 connections.

## Symptoms

- Nobody has an overview of interfaces.
- The same data transformed differently in several interfaces.
- Changes in one system break unknown consumers.

## Root Causes

- Project-by-project funding; no integration architecture or authoritative sources.

## Consequences

- High change cost; inconsistent data; fragile landscape.

## Detection

- Interface inventory and [[Data Lineage|lineage]] show multiple copies of the same entity with different transformations.

## Remediation

- Designate authoritative sources; introduce hubs or shared platforms; govern interfaces with [[Data Contract|contracts]].
- Do not put business rules in the central hub. Let it only pass data on, otherwise every change has to wait for the team of the hub.
- Choose the format per subject; see [[Select Canonical Model or Direct Mappings]].

## Alternative Patterns

[[Master Data Hub]], [[Change Data Capture]] to a shared platform, [[Data Contract]].

## When It May Be Acceptable

Very few systems with stable interfaces; see [[Direct Mapping]].
