---
id: DA-PRI-0008
type: principle
title: Each Data Element Has an Authoritative Source
domain: Architecture
layer:
- conceptual
- logical
status: proposed
quality: draft
confidence: high
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources:
  - "European Commission, New European Interoperability Framework, 2017, https://ec.europa.eu/isa2/sites/default/files/eif_brochure_final.pdf"
  - "Digitale Overheid, 12 eisen stelsel van basisregistraties, https://www.digitaleoverheid.nl/overzicht-van-alle-onderwerpen/stelsel-van-basisregistraties/12-eisen-stelsel-van-basisregistraties/"
evidence:
  - {type: source-check, ref: "European Interoperability Framework, section 4.3.3, base registries", date: 2026-12-30, note: "Grade B. Supports: a register is a trusted and authoritative source that others reuse, and one organisation is accountable for it. About registers of governments. Checked by an AI assistant."}
  - {type: source-check, ref: "Digitale Overheid, 12 eisen, requirements 2 and 3", date: 2026-12-30, note: "Grade A for Dutch base registers, in Dutch. Supports: government users must use the register, and must report data that seems wrong. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-30, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/219", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/241", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The change was accepted as one sentence."}
summary: For every shared data element, exactly one authoritative source is designated; other copies are derived and traceable to it.
aliases:
- Single Authoritative Source
- Which Version Is Right
applies-to:
- '[[Master Data]]'
- '[[Reference Data]]'
- '[[Data Integration]]'
assessed-by:
- '[[Authoritative Sources Are Designated]]'
---

# Each Data Element Has an Authoritative Source

## Statement

For every shared data element, exactly one authoritative source shall be designated; other copies are derived and traceable to it.

## Rationale

Multiple uncoordinated sources of the same fact produce contradictory answers and unresolvable reconciliation disputes.

## Implications

- Authoritative source is recorded as metadata per data element or data set.
- Several sources are allowed when each covers its own part, such as one per country. For each record there is still exactly one source.
- An error is reported to the source and corrected there, not only in the copy.
- Copies are read-only derivations with [[Data Lineage|lineage]].
- Where several systems legitimately create the same entity, a [[Master Data Hub]] defines authority per attribute.

- When the same data, list or document is kept in two places and corrected in both, choose which one leads. Edit only there, and replace the other copy; see [[One Existing System Leads]].

## Consequences

- Positive: defensible answers, simpler integration.
- Negative: may require re-platforming data entry.

## Applicability

Shared master, reference and key transactional data.

## Exceptions

Transitional states during [[Data Migration]], explicitly time-boxed.

## Related Principles

- [[Data Has an Accountable Owner]]
