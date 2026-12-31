---
id: DA-ADR-0040
type: decision
title: Keep a Small Format for Architecture Rules
domain: Decision Intelligence
layer:
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources:
- Open Policy Agent, Policy language, https://www.openpolicyagent.org/docs/policy-language
- W3C, Shapes Constraint Language (SHACL), 2017, https://www.w3.org/TR/shacl/
- ArchUnit, User guide, https://www.archunit.org/userguide/html/000_Index.html
evidence:
  - {type: source-check, ref: "Open Policy Agent, Policy language", date: 2026-12-24, note: "Grade A for the product. Supports: Rego is made for rules about structured data such as JSON and configuration files. Checked by an AI assistant."}
  - {type: source-check, ref: "W3C, SHACL", date: 2026-12-24, note: "Grade A. Supports: SHACL is a W3C Recommendation for checking RDF graphs against conditions. Version 1.2 was a draft on 17 December 2026. Checked by an AI assistant."}
  - {type: source-check, ref: "ArchUnit, User guide, introduction", date: 2026-12-24, note: "Grade A for the product. Supports: ArchUnit checks the architecture of Java code by reading compiled Java. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Keep architecture rules in a small format of our own with three kinds of checks, and use Rego beside it when an organisation needs a rule that does not fit.
decision_status: proposed
depends-on:
- '[[Use Markdown and Git as the Initial Knowledge Store]]'
---

# Keep a Small Format for Architecture Rules

## Context

Rules about somebody's architecture must be readable for architects, and a computer must be able to check them. The graph had a small format of its own, only for relationships in this graph.

## Problem

Do we extend our own format, or adopt an existing rule language?

## Options

1. Extend our own format.
2. SHACL, a standard for checking RDF graphs.
3. Rego, the language of Open Policy Agent.
4. ArchUnit, a library for checking Java code.

## Evaluation Criteria

Readable for an architect; can express our rules; little to install and maintain; usable by others.

## Trade-offs

We wrote the same four rules in each language and ran them on one fictitious architecture. The four rules: one owner, one source, every copy comes from the source, and personal data only in approved systems.

| | Own format | SHACL | Rego | ArchUnit |
|---|---|---|---|---|
| Finds the planted mistakes | all | all | all | three of the four rules, on example code |
| Size of the four rules | 4 lines of `assert` | 15 lines, and 20 to turn the file into RDF | 42 lines | 13 long lines of Java |
| To install | nothing extra | a Python library | a program of 65 MB | Java and two libraries |
| Limits | only checks that we built | awkward when a path depends on the data | an architect must learn a language | checks code, not data flows between systems |

## Decision

Proposed: option 1, with exactly three kinds of checks: how many values a field has, whether copies come from the source, and whether each system with a copy meets a condition. When somebody needs a rule that does not fit, use Rego on the same file first. When that happens for the third time, look at this decision again.

ArchUnit stays useful for another question: does the Java code follow the design?

## Consequences

- An architect can read a rule on its page, without learning a language.
- Each new kind of check is code that we have to write and test.
- Other tools cannot read our rules.

## Assumptions

- Most rules about data in an architecture fit the three kinds. This has only been tried on four rules.

## Constraints

- Some principles cannot be checked by a computer at all, such as [[Meaning Before Representation]] and [[Decisions Belong to Their Layer]]. A person has to judge them.

## Related Architecture

- [[Describe an Architecture in a Small YAML File]]
- [[Map the Metamodel to Published Vocabularies]]

## Open Questions

- The languages were compared by an AI assistant, not by architects who read the rules. Would they judge the same?
