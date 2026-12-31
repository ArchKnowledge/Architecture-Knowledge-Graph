---
id: DA-APT-0028
type: anti-pattern
title: Modernisation That Stops Halfway
domain: Architecture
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
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Cartwright, Horn and Lewis, Patterns of Legacy Displacement, https://martinfowler.com/articles/patterns-legacy-displacement/"
  - "Fowler, Strangler Fig, https://martinfowler.com/bliki/StranglerFigApplication.html"
evidence:
  - {type: source-check, ref: "Cartwright, Horn and Lewis, Patterns of Legacy Displacement", date: 2026-12-31, note: "Grade C, experience of a consultancy. Supports: replacements often stay half done, and it helps to decide what you want to reach, split the work and deliver part by part. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler, Strangler Fig", date: 2026-12-31, note: "Grade C, experience of a consultancy. Supports: gradual work gives value earlier and lowers the risk, old systems seldom have clean places to split them, and without a change in the way of working the new systems end up in the same state. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Renewal starts with energy and then loses its people and money, so that old and new both stay for good.
aliases:
- Half-Finished Modernisation
- Old and New Systems Both Keep Running
mitigated-by:
- '[[Modernisation Alongside New Features]]'
---

# Modernisation That Stops Halfway

## Problem

The new system runs for some of the work, and the old one for the rest. The team has moved on to something urgent. Now there are two systems to maintain instead of one.

## Symptoms

- Nobody knows a date on which the old system stops.
- People type the same data into both.
- "Temporary" connections are older than two years.

## Root Causes

- Time for renewal was not set apart, so each urgent feature took a little.
- The easy parts were done first, and success was celebrated there.
- Switching off the old part was not in the plan, or in anybody's task.

## Consequences

- Higher costs than before the renewal began.
- The next proposal to renew something is not believed.

## Detection

- Count the old parts that were switched off in the past year. Zero is the sign.

## Remediation

- Stop with new parts. Finish the one that is furthest, and switch its old part off.
- Give the renewal its own time and money, and somebody who guards them.
- Or decide openly to stop, and remove what was half built.

## Alternative Patterns

[[Modernisation Alongside New Features]]; [[Replacement in Steps]].

## When It May Be Acceptable

When the part that is left is safe, hardly changes and has an owner. Then call it finished, and write that down.
