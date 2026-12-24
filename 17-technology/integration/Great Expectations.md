---
id: DA-TEC-0021
type: technology
title: Great Expectations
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
  - "Great Expectations documentation, GX Core overview, https://docs.greatexpectations.io/docs/core/introduction/gx_overview"
evidence:
  - {type: source-check, ref: "Great Expectations, GX Core overview", date: 2026-12-24, note: "Grade A for the product itself. Supports: rules about data as tests, checkpoints that run them in production, and actions such as a message after a result. Checked by an AI assistant."}
summary: Open-source Python library that tests data against rules that you write down.
vendor: Great Expectations (open source)
technology_version: not pinned
lifecycle_status: current
implements:
- '[[Data Quality Monitoring]]'
- '[[Data Quality Gate]]'
---

# Great Expectations

## Purpose

Check data at a fixed point in a flow, and act on the result.

## Capabilities

- Describes rules about data as tests.
- Runs a set of tests at a checkpoint in a flow.
- Starts an action after a result, such as a message.

## Limitations

- Somebody has to write and maintain the rules.
- Whether the flow stops after a failure is up to your flow, and not to the library.

## Architecture Role

Checkpoint between two steps of a data flow.

## Applicable Patterns

[[Data Quality Monitoring]], [[Data Quality Gate]]

## Alternatives

Checks in the database itself; Soda.

## Integration

Is called from Python, for example from a step in [[Apache Airflow]].

## Verification Notes

An example of the pattern, not a recommendation. Versions and support dates were not looked up.
