---
id: DA-EXA-0003
type: example
title: Merged Clinics Patient Data Example
domain: Examples & Case Studies
status: proposed
quality: draft
confidence: medium
epistemic_status: hypothesis
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.2.3
created: 2026-12-24
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.3, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/264", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Fictitious worked example of three merged clinics that bring their patient data together with care for safety and privacy, in six decisions.
consumes:
- '[[Select Record Matching Approach]]'
- '[[Select Master Data Hub Style]]'
- '[[Select Data Access Model]]'
- '[[Select Personal Data Protection Technique]]'
- '[[Select Encryption Key Management]]'
- '[[Select Retention and Archiving Approach]]'
steps:
- decision: '[[Select Record Matching Approach]]'
  situation: "The clinics have no common number that is always filled in. Simple rules miss too many patients. Showing a doctor the data of the wrong patient is dangerous."
  facts: {matching.shared_identifier: false, matching.few_records: false, matching.rules_are_enough: false, matching.false_match_harmful: true}
  advice: [Matching by Score]
- decision: '[[Select Master Data Hub Style]]'
  situation: "All systems need the same patient details during care. The clinics keep their own systems for now, and these can take over changes."
  facts: {mdm.shared_entity: true, mdm.is_code_list: false, mdm.existing_can_lead: false, mdm.operational_consistency: true, mdm.single_authoring_point: false, mdm.sources_accept_updates: true}
  advice: [Master Data Hub]
- decision: '[[Select Data Access Model]]'
  situation: "A doctor may only see patients whom they treat. Who treats whom is recorded well. In an emergency, another doctor must be able to open the file at once."
  facts: {access.depends_on_record: true, access.properties_reliable: true, access.by_relationship: true, access.refusal_harms: true}
  advice: [Relationship-Based Access Control, Emergency Access]
- decision: '[[Select Personal Data Protection Technique]]'
  situation: "Researchers follow the course of an illness per patient, but do not need to know who it is."
  facts: {privacy.only_for_testing: false, privacy.not_needed: false, privacy.records_per_person: true, privacy.identity_needed: false, privacy.cannot_delete_records: false}
  advice: [Pseudonymisation]
- decision: '[[Select Encryption Key Management]]'
  situation: "The clinics want to show who used the keys, and to block them after an incident. There is a security team."
  facts: {keys.supplier_must_not_read: false, keys.must_stay_outside: false, keys.own_control: true, keys.can_manage: true}
  advice: [Own Keys in the Key Service]
- decision: '[[Select Retention and Archiving Approach]]'
  situation: "Files of patients who left must be kept for years, but are seldom opened."
  facts: {retention.on_hold: false, retention.reason_to_keep: true, retention.keep_for_good: false, retention.needed_often: false}
  advice: [Separate Archive]
---

# Merged Clinics Patient Data Example

## Context

**Fictitious.** Three clinics merge. Each has its own patient system with its own numbers. Doctors want one view of a patient. Researchers want to use the data as well. No real organisation, data or outcome is described.

## Illustration

Each step takes one decision. The answers come from the situation, and the advice from the decision tree. A test runs every step again after each change of this knowledge base.

<!-- BEGIN GENERATED -->
1. **[[Select Record Matching Approach]]**. The clinics have no common number that is always filled in. Simple rules miss too many patients. Showing a doctor the data of the wrong patient is dangerous.
    - Do nearly all records carry the same recognised number, such as a company registration number, and is it nearly always right? **No**
    - Are the records that you still have to match so few that people can compare them all within a few days, and is it needed only once? **No**
    - Does a test with real records show that a few written rules find enough of the matches? **No**
    - Does a false match do real harm, such as showing the data of one person to another? **Yes**
    - Advice: [[Matching by Score]]
2. **[[Select Master Data Hub Style]]**. All systems need the same patient details during care. The clinics keep their own systems for now, and these can take over changes.
    - Is the entity shared by more than one system or process with material cost of inconsistency? **Yes**
    - Is it a code list or classification rather than a business entity? **No**
    - Can one of the systems or files that you have now be the only place where this data is changed, while the others take a copy? **No**
    - Is consistency needed operationally, not only for analytics? **Yes**
    - Can authoring be moved to one place? **No**
    - Can source systems accept updates back from the hub? **Yes**
    - Advice: [[Master Data Hub]]
3. **[[Select Data Access Model]]**. A doctor may only see patients whom they treat. Who treats whom is recorded well. In an emergency, another doctor must be able to open the file at once.
    - Does access depend on the record itself, such as its region or classification, and not only on someone's job? **Yes**
    - Are the properties that decide this recorded reliably, for both users and data? **Yes**
    - Does the link between a person and a single record decide, such as a doctor and their own patients, rather than a shared property such as a region? **Yes**
    - Can people be harmed when access is refused at the wrong moment, such as in an emergency? **Yes**
    - Advice: [[Relationship-Based Access Control]], [[Emergency Access]]
4. **[[Select Personal Data Protection Technique]]**. Researchers follow the course of an illness per patient, but do not need to know who it is.
    - Is the data only meant for building or testing software? **No**
    - Can the purpose reasonably be reached without collecting or using data about people? **No**
    - Does the purpose need separate records per person, rather than totals? **Yes**
    - Must the user know who the person is, for example to contact them? **No**
    - Will the data be stored where single records cannot be deleted, such as an event store? **No**
    - Advice: [[Pseudonymisation]]
5. **[[Select Encryption Key Management]]**. The clinics want to show who used the keys, and to block them after an incident. There is a security team.
    - Must the party that stores the data be unable to read it, even its administrators? **No**
    - Does a law or contract say that the keys must stay outside the platform that stores the data? **No**
    - Must you be able to block the key yourself, or show who used it? **Yes**
    - Can somebody look after keys for years: rights, replacing them, and practising what to do after a loss? **Yes**
    - Advice: [[Own Keys in the Key Service]]
6. **[[Select Retention and Archiving Approach]]**. Files of patients who left must be kept for years, but are seldom opened.
    - Is the data needed for a running or expected dispute, investigation or audit? **No**
    - Is there still a legal duty to keep the data, or a purpose that is written down? **Yes**
    - Must the data be kept for good, for example because a law on public archives says so? **No**
    - Do people need the data regularly, or must they have it within seconds? **No**
    - Advice: [[Separate Archive]]
<!-- END GENERATED -->

## Lessons

- The order matters. Without good matching, the hub, the access rules and the archive all work with the wrong patient.
- One set of data gets two kinds of protection: doctors see the name, researchers do not.
- The advice does not say how long files must be kept, or whether the research is allowed. Those are questions for the [[Privacy Specialist]] and the law of the country.
