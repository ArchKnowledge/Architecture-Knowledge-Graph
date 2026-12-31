---
id: DA-PRC-0001
type: process
title: Knowledge Change Review Process
domain: Architecture Governance
layer:
- cross-layer
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-09-29
updated: 2026-12-31
sources: []
evidence:
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.2.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/298", note: "Prepared by an AI assistant. Verdict: good, given on a description of the changes. Whether the reviewer read the whole page was not asked."}
summary: The process by which a proposed change to the knowledge graph is checked, merged and shown on the website, and by which it can later be reviewed and approved in separate steps.
part-of:
- '[[Knowledge Repository Governance]]'
governed-by:
- '[[Status Change Requires Governance Record]]'
- '[[Separate Decision per Governance Level]]'
- '[[Separation of Duties in Approval]]'
---

# Knowledge Change Review Process

## Purpose

Bring a change into the knowledge graph through a pull request, and keep clear what a computer checked, what a person reviewed and what is approved. Machine-readable: `00-system/governance/review-process.yaml`.

## Trigger

A pull request.

## Steps

A change is merged first. Review and approval are separate steps, which can come later.

**Every change**

1. **Submit** — the contributor opens a pull request with the template, and says whether AI helped.
2. **Validate** — the workflows ci and governance-check run; the report is in the job summary.
3. **Merge** — the pull request merges when all required checks pass. It waits for the owner of the repository when somebody else opened it, when it names a person in a role, when it records a person's review, or when it moves a topic beyond `proposed`.
4. **Show** — the website follows after every merge. A topic on the website is still `proposed`: being on the website does not mean that it is approved.

**Review by a person**

5. **Content review** — a reviewer judges the topic with the [[Knowledge Quality Model]]. The review is recorded in `evidence` and repeated after two years.

**Approval**

6. **Ready** — the reviewer names the owner and moves the topic to `validated`. That is possible only with a review of this version.
7. **Decide** — a second person with the right role reads it and decides. A topic with several layers needs one decision per level: semantic → information model → data architecture → technical ([[Decision Rights Model]]).
8. **Record** — the decision is added as a governance record, in the same pull request as the new status.
9. **Release** — later, the publisher adds a publication record and tags a release.

`docs/APPROVE.md` in the repository shows what to fill in. On 31 December 2026, steps 6 to 9 have not been used yet: nothing is approved.

## Inputs

Pull request, validation report, governance levels required.

## Outputs

A merged change and its history in Git. After a review: a record in `evidence`. After an approval: a governance record.

## Roles

Contributor, repository owner, reviewer, approvers per level, publisher — see `00-system/governance/roles.yaml`.
