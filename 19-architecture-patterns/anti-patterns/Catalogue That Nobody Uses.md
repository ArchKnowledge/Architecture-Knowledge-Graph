---
id: DA-APT-0022
type: anti-pattern
title: Catalogue That Nobody Uses
domain: Metadata Management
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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-24
sources:
  - "UK Government Data Quality Hub, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
evidence:
  - {type: source-check, ref: "GOV.UK, Data Quality Framework guidance, metadata section", date: 2026-12-24, note: "Grade B. Supports: metadata has to be kept up to date and its quality measured, for which somebody has to be responsible. Checked by an AI assistant."}
summary: An organisation buys a catalogue, loads all tables into it, and expects people to come.
aliases:
- Empty Catalogue
- Metadata Swamp
mitigated-by:
- '[[Shared List of Data Sets]]'
- '[[Metadata Is Captured by Design]]'
---

# Catalogue That Nobody Uses

## Problem

The catalogue shows ten thousand tables. Nine thousand have no explanation, and nobody opens it after the first week.

## Symptoms

- People still ask a colleague where the data is.
- Most entries have no owner.
- Success is measured by the number of tables in it.

## Root Causes

- The product came first, and the question came later.
- Nobody got time to describe data.

## Consequences

- The costs continue without a result.
- The next attempt gets less support.

## Detection

- Count how many people searched last month, and how many found what they needed.
- Look at the ten most used data sets. Do they have an owner and an explanation?

## Remediation

- Start again with one question that people really have, such as "which turnover table is right?".
- Describe the most used data sets first, and hide the rest.
- Make the description part of the work; see [[Metadata Is Captured by Design]].

## Alternative Patterns

[[Shared List of Data Sets]] until it is clear what people need.

## When It May Be Acceptable

As a technical inventory for a move or a security check. Then say that it is only that.
