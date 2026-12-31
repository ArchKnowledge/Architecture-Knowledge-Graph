---
id: DA-PRC-0002
type: process
title: Settling a Disagreement about Shared Data
domain: Data Governance
layer:
- business
- semantic
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.1.0
created: 2026-12-31
updated: 2026-12-31
sources:
  - "Apache Software Foundation, Decision making, https://community.apache.org/committers/decisionMaking.html"
  - "Bezos, 2016 Letter to Shareholders, Amazon, 2017, https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders"
  - "GitLab, Directly Responsible Individuals, https://handbook.gitlab.com/handbook/people-group/directly-responsible-individuals/"
  - "Resnick, On Consensus and Humming in the IETF, RFC 7282, 2014, https://www.rfc-editor.org/rfc/rfc7282.html"
evidence:
  - {type: source-check, ref: "Apache, section Lazy consensus", date: 2026-12-31, note: "Grade C, how one community works. Supports: announce a plan, wait a fixed time, usually 72 hours, and go on when nobody objects. An objection needs a reason. Checked by an AI assistant."}
  - {type: source-check, ref: "Bezos 2016", date: 2026-12-31, note: "Grade C, the opinion of one manager. Supports: when views really differ, more meetings do not help. Bring it to somebody higher quickly, otherwise whoever has the most stamina wins. Checked by an AI assistant."}
  - {type: source-check, ref: "GitLab handbook", date: 2026-12-31, note: "Grade C, how one company works. Supports: one named person has the final say, and listens to others first. Checked by an AI assistant."}
  - {type: source-check, ref: "RFC 7282, section 3", date: 2026-12-31, note: "Grade C, how one standards body works. Supports: a group can decide when every objection has been looked at, even if not everybody agrees, and the chair judges that. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/284", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: How two domains settle a disagreement about shared data, such as a definition - who decides, by when, and what holds when nobody decides.
aliases:
- Who Decides When Data Owners Disagree
- Escalation of Data Disagreements
- Departments Disagree about a Definition
part-of:
- '[[Decision Rights Model]]'
---

# Settling a Disagreement about Shared Data

## Purpose

Two domains disagree about data that both use, such as what "customer" means. This process makes sure that somebody decides, by an agreed day, and that everybody knows what holds until then.

It is for [[Federated Data Governance]], and for any other place where domains share data.

## Trigger

Two owners do not agree about a shared definition, name, number or quality rule.

First ask whether it has to be settled at all. When each domain can keep its own meaning under its own name, do that; see [[Bounded Context]]. Only settle what must be the same.

## Steps

1. **Write it down.** One page: the options, what each one costs both sides, and what goes wrong today. The experts of both domains write it together.
2. **The owners try to agree**, by a fixed day.
3. **Somebody decides**, by a fixed day. Choose in advance who that is; see the ways below.
4. **Nobody decided in time?** Then the fallback holds; see below.
5. **Record the decision**, with the reason and who took it. Everybody follows it, also those who disagreed.
6. **Open it again only for new facts**, not because somebody still disagrees.

### Ways to Decide

| Way | Fits when | Watch out for |
|---|---|---|
| Nobody objects before the deadline | The change is small and easy to undo | Silence can also mean that nobody read it |
| The manager above both owners | There is a clear line of managers | In a large organisation that person sits high, and knows little of the subject |
| One named person for each subject | The same subject comes back often | It needs somebody whom both sides trust |
| A group with somebody from every domain, and a chair who decides | The rule touches many domains | It takes the most time |
| The experts of the domains | The question is about facts or technique, not about interests | They come from the same domains, so give one of them the final say |

You can combine them, for example the manager first and the experts when the deadline has passed.

### What Holds When Nobody Decides

| Fallback | Fits when |
|---|---|
| Each domain keeps its own meaning, under its own name | The safest start, because nothing breaks |
| The experts decide | A choice is needed, and either answer would work |
| The proposal holds for now, with a date to look again | Waiting costs more than a wrong choice |
| It goes one level higher | The damage of a wrong choice is large |

A fallback is not for rules about privacy, security or the law. Those need a decision by somebody who may take it.

### Deadlines

Choose short ones, and name the day instead of "soon". A start that you can adjust: ten working days for the owners, and five for whoever decides after them.

## Inputs

- The two definitions or rules, and where each is used.
- The list of rules that hold for all domains.

## Outputs

- One decision with its reason, kept where people look up the definition, such as the [[Business Glossary]].
- A change of the [[Data Contract]], when shared data changes.

## Roles

- [[Data Owner]]: tries to agree first, and follows the decision.
- [[Domain Expert]]: writes down the options and their costs. Decides only when that was agreed in advance.
- Whoever decides: chosen in advance, with the right to do so; see [[Decision Rights Model]].

## Open Questions

- The deadlines and the choice of a way for each situation are our own advice. The sources describe how single organisations work, not what works best.
