---
id: DA-CON-0002
type: concept
title: Information Architecture
domain: Architecture
layer:
- conceptual
- semantic
- information
status: proposed
quality: draft
confidence: medium
epistemic_status: expert-interpretation
maturity: 2
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "Fong & Goldfine (eds.), Information Management Directions: The Integration Challenge, NIST Special Publication 500-167, 1989, https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication500-167.pdf"
evidence:
  - {type: source-check, ref: "NIST SP 500-167, section 7.2, Information architecture", date: 2026-12-26, note: "Grade B. Supports in part: a level that serves the information needs of the business, says what information is needed and in which form, and links it to who makes and uses it. Not covered: classification, and helping people to find information. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/256", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
definition: The structuring of information — its meaning, organisation, classification and relationships — so that people and processes can find, understand and use it consistently.
related-to:
- '[[Data Architecture]]'
has-part:
- '[[Information Model]]'
- '[[Taxonomy]]'
depends-on:
- '[[Semantic Model]]'
---

# Information Architecture

## Definition

Information Architecture is the structuring of information — its meaning, organisation, classification and relationships — so that people and processes can find, understand and use it consistently.

## Explanation

Information architecture concentrates on the upper and middle [[Architecture Layer|layers]]: which information the organisation needs, how it is classified ([[Taxonomy]]), how it is represented as an [[Information Model]], and how it relates to business processes. It consumes meaning from the [[Semantic Model]] and hands representation choices to the [[Logical Data Model]].

## Distinctions

- Compared with [[Data Architecture]]: information architecture is more concerned with meaning, structure and use; data architecture additionally addresses realization, integration, storage and operations.
- In user-experience design, "information architecture" also denotes navigation and content structure of websites. That usage is out of scope here.

## Examples

- A classification scheme for product documents used by several departments.
- An information model of "Case", "Party" and "Decision" for a public-sector organisation.

## Open Questions

- Different frameworks draw the boundary with data architecture differently; flagged, not resolved.
- The source also counts the presentation form and format of information as information architecture. This object leaves representation choices to the [[Logical Data Model]].
