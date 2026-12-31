---
id: DA-PAT-0138
type: pattern
title: One Script for All Steps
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
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "GitHub Docs, Understanding GitHub Actions, https://docs.github.com/en/actions/get-started/understand-github-actions"
  - "The Turing Way, Reproducibility with Make, https://book.the-turing-way.org/reproducible-research/make/"
evidence:
  - {type: source-check, ref: "GitHub Docs, Understanding GitHub Actions, jobs", date: 2026-12-31, note: "Grade A for this product. Supports: the steps of one job run in order and depend on each other, and a workflow can start at set times. Checked by an AI assistant."}
  - {type: source-check, ref: "The Turing Way, Reproducibility with Make", date: 2026-12-31, note: "Grade B, a handbook for researchers. Supports: one file can say which steps an analysis has and in which order they run, with a tool that is easy to learn and available on many platforms. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/243", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Put all steps of a small pipeline in one script that runs them in order, stops at the first mistake, and is started by one timer.
realizes:
- '[[Data Integration]]'
aliases:
- Single-Job Pipeline
- Run Script
no_example_product: Every platform can run a script at a set time.
---

# One Script for All Steps

## Problem

A few steps have to run after each other, not all in the same tool. Managing them with something extra would be more work than the steps themselves.

## Context

A handful of jobs, looked after by one person or one small team.

## Forces

- Little to maintain vs. hard to follow when the number of jobs grows.

## Solution

Write one script that starts the steps in the right order. Let it stop as soon as a step fails, and send a message. Start it with one timer. Make sure that the whole script can run again without double data; see [[Repeatable Load Step]]. Keep the script with the rest of the code, and keep passwords out of it. Let something else notice when it has not run at all.

## Architecture

```text
timer → script: collect → check → transform → publish → done
                   └ a step fails → stop, and send a message
```

## Advantages

- The order is written down in one place.
- No extra system.

## Disadvantages

- After a failure, everything usually runs again from the start.
- With several scripts, you have to look at each one to see what happened.

## Risks

- A step fails, but the script goes on and publishes half the data. Test this once by letting a step fail on purpose.
- The number of scripts grows until nobody can follow them. Then move to a [[Separate Orchestrator]].

## When to Use

- A handful of jobs that one person or team can keep an eye on.

## When Not to Use

- Many jobs, or several teams that wait for each other → [[Separate Orchestrator]].
- All steps run on one platform with its own workflow function → [[Workflow Inside the Platform]].

## Alternatives

[[Workflow Inside the Platform]]; [[Separate Orchestrator]].

## Examples

- Once a week, a script collects public figures, checks them and publishes a new page. The owner gets a message when the check fails.

## Related Decisions

- [[Select Pipeline Orchestration]]
