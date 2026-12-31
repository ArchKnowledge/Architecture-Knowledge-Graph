---
id: DA-FWK-0001
type: framework
title: Architecture Decision Framework
domain: Decision Intelligence
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: A structured, machine-readable sequence for taking architecture decisions - question, criteria, conditions, alternatives, consequences, decision, evidence - that links each stage to knowledge objects.
stages:
- id: question
  name: Question
  question: What must be decided, at which architecture layer?
  output: problem statement and layer
- id: criteria
  name: Decision criteria
  question: Which criteria matter, and how much?
  output: weighted criteria (scoring model)
- id: conditions
  name: Conditions
  question: Which facts about the situation hold?
  output: decision facts (decision-facts.yaml)
- id: alternatives
  name: Possible alternatives
  question: Which options apply under these conditions?
  output: options from decision trees and recommendation rules
- id: consequences
  name: Consequences
  question: What does each option imply, including risks and costs?
  output: trade-offs from pattern objects
- id: decision
  name: Decision
  question: Which option is chosen, by whom, with which rationale?
  output: architecture decision record
- id: evidence
  name: Evidence
  question: What supports the decision and its approval?
  output: evidence and governance record
supports:
- '[[Architecture Decision]]'
constrained-by:
- '[[Architecture Decisions Are Traceable]]'
- '[[Decisions Belong to Their Layer]]'
realizes:
- '[[Architecture Decision Management Capability]]'
---

# Architecture Decision Framework

## Purpose

Make architecture decisions reproducible and machine-supported: every stage has a defined output that is itself structured knowledge, so decision support does not live only in prose or in AI prompts.

## Structure

<!-- BEGIN GENERATED -->
1. **Question** — What must be decided, at which architecture layer? *(output: problem statement and layer)*
2. **Decision criteria** — Which criteria matter, and how much? *(output: weighted criteria (scoring model))*
3. **Conditions** — Which facts about the situation hold? *(output: decision facts (decision-facts.yaml))*
4. **Possible alternatives** — Which options apply under these conditions? *(output: options from decision trees and recommendation rules)*
5. **Consequences** — What does each option imply, including risks and costs? *(output: trade-offs from pattern objects)*
6. **Decision** — Which option is chosen, by whom, with which rationale? *(output: architecture decision record)*
7. **Evidence** — What supports the decision and its approval? *(output: evidence and governance record)*
<!-- END GENERATED -->

## How to Apply

1. State the question and its [[Architecture Layer|layer]]; check that the decision belongs there ([[Decisions Belong to Their Layer]]).
2. Establish the facts (conditions) using the controlled vocabulary in `00-system/taxonomy/decision-facts.yaml`.
3. Generate alternatives: run the relevant decision tree (`dakb.py decide`, e.g. [[Database History Pattern Decision Tree]]) and recommendation rules (`dakb.py recommend`).
4. Compare alternatives with a scoring model where one exists (`dakb.py score`, e.g. [[History Strategy Scoring Model]]), adjusting weights to the context.
5. Record the decision as an architecture decision (template: `00-system/templates/ADR Template.md`) linking the options, criteria and principles.
6. Attach evidence and take the decision through governance ([[Separate Decision per Governance Level]]).

`dakb.py advise` combines steps 2 to 4 for one decision, such as [[Select Historical Data Strategy]]: it uses the questions of the tree, the rules and the scores together.

## Limitations

The framework structures a decision; it does not take it. Scores and rules are expert judgement with declared confidence, not optimisation.
