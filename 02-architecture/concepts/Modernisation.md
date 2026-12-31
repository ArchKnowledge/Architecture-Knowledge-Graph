---
id: DA-CON-0048
type: concept
title: Modernisation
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
  - "UK Government, Managing legacy technology, page updated 2026-10-15, https://www.gov.uk/guidance/managing-legacy-technology"
  - "Fowler, Strangler Fig, https://martinfowler.com/bliki/StranglerFigApplication.html"
evidence:
  - {type: source-check, ref: "UK Government 2026, principle 1", date: 2026-12-31, note: "Grade B. Supports: retiring technology gradually is generally cheaper and simpler than one large project, and needs extra time and budget with each change. It gives no figures. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler, Strangler Fig", date: 2026-12-31, note: "Grade C, experience of a consultancy. Supports: gradual work gives value earlier and lowers the risk, old systems seldom have clean places to split them, and without a change in the way of working the new systems end up in the same state. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
aliases:
- Modernization
- Legacy Modernisation
- Application Modernisation
definition: The renewal of software that an organisation already has, so that it can be kept safe and changed again.
maturity: 1
related-to:
- '[[Technical Debt]]'
---

# Modernisation

## Definition

Modernisation is the renewal of software that an organisation already has, so that it can be kept safe and changed again.

## Explanation

It can be small or large: a newer version, a cleaner part, a looser connection, or a replacement. The goal is not new technology. The goal is that a change takes days again instead of months, or that a risk is gone.

Write down that goal in figures before you begin, for example how long a change takes now.

## Distinctions

- Modernisation ≠ moving to the cloud. See [[Moved to the Cloud Unchanged]].
- Modernisation ≠ buying new. For one piece of software, [[Select Build or Buy]] helps to choose.

## Examples

- A bank puts one interface in front of its old payment system, and then replaces that system part by part.
