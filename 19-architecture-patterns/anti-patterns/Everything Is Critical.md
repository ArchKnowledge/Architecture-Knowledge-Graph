---
id: DA-APT-0029
type: anti-pattern
title: Everything Is Critical
domain: Data Governance
layer:
- business
- logical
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
  - "UK Government, The Government Data Quality Framework: guidance, https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance"
  - "Microsoft, Critical data elements in Unified Catalog, https://learn.microsoft.com/en-us/purview/unified-catalog-critical-data-elements"
evidence:
  - {type: source-check, ref: "UK Government, guidance, identify your critical data", date: 2026-12-31, note: "Grade B. Supports: not all data is critical, critical data is what success and important decisions depend on, ask what happens when its quality is low, and pick out the fields with the most impact. Checked by an AI assistant."}
  - {type: source-check, ref: "Microsoft, Critical data elements", date: 2026-12-31, note: "Grade C, a supplier about its own product, which it is ending. Supports: one critical data element stands for columns with different names in several tables, and guarding the quality of all data alike is impractical and costly. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/294", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: The list of critical data grows until it holds nearly everything, so that nothing gets extra care any more.
aliases:
- Too Many Critical Data Elements
mitigated-by:
- '[[Full Care for Critical Data]]'
- '[[Basic Rules for All Data]]'
---

# Everything Is Critical

## Problem

Every department wants its own fields on the list, and nobody dares to say no. In the end there are hundreds of critical elements, and they are guarded as badly as all the others.

## Symptoms

- Nobody can name the ten most important elements.
- Most elements have no check, or an owner who does not know it.
- Nothing ever leaves the list.

## Root Causes

- It began with a list of all fields, and not with an important use.
- "Critical" was asked without "for what?" and "what happens when it is wrong?".
- Being on the list seems to say that your work is important.

## Consequences

- The work of guarding is spread so thin that real faults are missed.
- People stop taking the word seriously.

## Detection

- Take ten elements from the list, and ask who solved the last fault in each. If nobody knows, the list is only paper.

## Remediation

- Write the use and the harm behind each element. Remove those for which nobody can.
- Let whoever adds one also name its owner and its check.
- Set a limit for each use, for example ten.

## Alternative Patterns

[[Full Care for Critical Data]] for a few; [[Basic Rules for All Data]] for the rest.

## When It May Be Acceptable

When a law or supervisor names a long list. Then keep that list, and mark within it what does the most harm.
