---
id: DA-CON-0045
type: concept
title: Data Sharing Agreement
domain: Data Governance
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
version: 0.2.0
created: 2026-12-24
updated: 2026-12-31
sources:
  - "Regulation (EU) 2016/679 (GDPR), Articles 26 and 28, https://gdpr-info.eu/art-28-gdpr/"
  - "UK Central Digital and Data Office, Data Sharing Governance Framework, https://www.gov.uk/government/publications/data-sharing-governance-framework/data-sharing-governance-framework"
  - "NIST, SP 800-47 Rev. 1, Managing the Security of Information Exchanges, 2021, https://csrc.nist.gov/pubs/sp/800/47/r1/final"
  - "Regulation (EU) 2016/679 (GDPR), Article 33, https://gdpr-info.eu/art-33-gdpr/"
evidence:
  - {type: source-check, ref: "GDPR, Articles 26 and 28", date: 2026-12-24, note: "Grade A for personal data in the EU. Supports: who works with personal data for another needs a contract with subject, duration, purpose, kind of data, instructions, security, help, deletion or return, and proof; organisations that decide together lay down who does what. Checked by an AI assistant."}
  - {type: source-check, ref: "GOV.UK, Data Sharing Governance Framework", date: 2026-12-24, note: "Grade B. Supports: agreements are essential for good data sharing, and are best made by both sides together, with specialists involved early. Checked by an AI assistant."}
  - {type: source-check, ref: "NIST SP 800-47 Rev. 1, abstract", date: 2026-12-24, note: "Grade B; only the abstract was read. Supports: data needs about the same protection at the receiver as at the sender, before, during and after the exchange, and agreements help to manage that. Checked by an AI assistant."}
  - {type: source-check, ref: "GDPR, article 33(2)", date: 2026-12-31, note: "Grade A for personal data in the EU. Supports: who works with personal data for another reports a leak to them without undue delay. The same day is our own example, not a limit in the law. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/254", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
aliases:
- Data Exchange Agreement
- Information Exchange Agreement
definition: What two or more organisations have agreed about data that one gives to the other, such as its purpose, protection, reuse and deletion.
maturity: 1
---

# Data Sharing Agreement

## Definition

A Data Sharing Agreement is what two or more organisations have agreed about data that one gives to the other, such as its purpose, protection, reuse and deletion.

## Explanation

Once the data has left, you can no longer look over anyone's shoulder. What remains is what you agreed. An agreement answers at least these questions:

| Question | Example |
|---|---|
| Which data, and for what purpose? | addresses, to deliver parcels |
| Who decides, and who only carries out? | the shop decides, the carrier carries out |
| Who may see it, and may it be passed on? | only planners and drivers; not passed on |
| How is it protected? | encrypted, and access is recorded |
| When does it end, and is it deleted? | 30 days after delivery |
| Whom do you call when something goes wrong? | a name and a number on both sides |
| How soon do you tell each other about a leak? | the same day |

For personal data, the law decides part of this. In the EU, see the [[GDPR]]. Ask a [[Privacy Specialist]] or lawyer, because this text is no legal advice.

## Distinctions

- A data sharing agreement ≠ a [[Data Contract]]. The contract says what the data looks like and how reliable it is. The agreement says what the receiver may do with it.
- An agreement ≠ permission by law. Both can be needed.

## Examples

- A shop and a carrier agree that addresses are used for delivery only, and are deleted after 30 days.

## Related Decisions

- [[Select Data Sharing Between Organisations]]
