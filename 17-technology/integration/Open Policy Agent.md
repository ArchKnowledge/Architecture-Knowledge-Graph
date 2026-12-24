---
id: DA-TEC-0015
type: technology
title: Open Policy Agent
domain: Technologies
status: proposed
quality: draft
confidence: medium
epistemic_status: common-practice
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "Open Policy Agent, documentation, https://www.openpolicyagent.org/docs"
  - "Open Policy Agent documentation, Using OPA in CI/CD pipelines, https://www.openpolicyagent.org/docs/cicd"
evidence:
  - {type: source-check, ref: "Open Policy Agent, documentation", date: 2026-12-24, note: "Grade A for the product itself. Supports: rules as text in their own language, decisions based on any structured input, separate from the software that carries them out. Checked by an AI assistant."}
  - {type: source-check, ref: "Open Policy Agent, Using OPA in CI/CD pipelines", date: 2026-12-24, note: "Grade A for the product itself. Supports: checking configurations against rules before code reaches production. Checked by an AI assistant."}
summary: Open-source engine that decides on access with rules, separate from the application that asks.
vendor: Cloud Native Computing Foundation (open source)
technology_version: not pinned
lifecycle_status: mature
implements:
- '[[Architecture Checks in the Delivery Pipeline]]'
- '[[Attribute-Based Access Control]]'
aliases:
- OPA
---

# Open Policy Agent

## Purpose

Keep the rules for access in one place, instead of in every application.

## Capabilities

- Checks files against rules in a delivery pipeline.
- Compares properties of the user, the data and the situation.
- Rules are text, so you can review and test them like code.*

## Limitations

- It only decides. The application still has to ask, and to obey the answer.
- The rules have their own language, Rego, which people have to learn.

## Architecture Role

Decision point for access, beside applications and interfaces.

## Applicable Patterns

[[Architecture Checks in the Delivery Pipeline]], [[Attribute-Based Access Control]], [[Role-Based Access Control]]

## Alternatives

Rules inside a database; services of cloud suppliers.

## Integration

An application sends the facts as JSON, and gets the decision back.

## Verification Notes

An example of the pattern, not a recommendation. The limitations marked with * come from general knowledge and were not checked. Versions and support dates were not looked up.
