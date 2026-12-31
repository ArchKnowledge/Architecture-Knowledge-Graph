---
id: DA-MTH-0011
type: method
title: Small Plan to Reduce Debt
domain: Architecture
layer:
- business
- logical
- technical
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
  - "European Commission, SME definition, https://single-market-economy.ec.europa.eu/smes/sme-fundamentals/sme-definition_en"
  - "Fowler, Technical Debt, 2019, https://martinfowler.com/bliki/TechnicalDebt.html"
  - "UK Government, Managing legacy technology, page updated 2026-10-15, https://www.gov.uk/guidance/managing-legacy-technology"
evidence:
  - {type: source-check, ref: "European Commission, SME definition", date: 2026-12-31, note: "Grade A for the limits. Supports: small is fewer than 50 staff, and medium-sized fewer than 250. There are also limits for turnover, which this page leaves out. Checked by an AI assistant."}
  - {type: source-check, ref: "Fowler 2019, Technical Debt", date: 2026-12-31, note: "Grade C, experience. Supports: the extra work for each new feature is the interest, and cleaning up only pays where more changes will follow. Checked by an AI assistant."}
  - {type: source-check, ref: "UK Government 2026, principle 1", date: 2026-12-31, note: "Grade B. Supports: retiring technology gradually is generally cheaper and simpler than one large project, and needs extra time and budget with each change. It gives no figures. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/291", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Reduce debt in technology, software, data and knowledge with a few hours a month and a short list, in a version for a small, a medium and a large organisation.
aliases:
- Debt Reduction Plan
- Plan Against Technical Debt
- Catching Up on Overdue Maintenance
related-to:
- '[[Debt in Systems and Data]]'
---

# Small Plan to Reduce Debt

## Purpose

Get [[Debt in Systems and Data]] under control without a large project.

Choose the plan by the number of people: **small** is fewer than 50, **medium** is 50 to 249, and **large** is 250 or more. That is the division of the European Union by staff. A company of 30 people that makes software can better use the plan for medium.

## Steps

The same five steps hold for every size:

1. **First what cannot wait.** Something that is unsafe, or against the law, is solved now and does not go on the list.
2. **Make a short list.** Write for each point what it costs: hours each month, or work that stops.
3. **Choose a few**, where you lose the most time or where something can go wrong. Leave the rest alone on purpose.
4. **Set apart a fixed time**, with one name who guards it.
5. **Stop the new debt.** One simple rule for each kind is enough to begin with.

Look back after each round: which hours did it save?

### Small: fewer than 50 people

One person guards the list, for example the owner or the office manager. **Time: half a day a month. List: at most five points.**

| Kind | First step | Rule against new debt |
|---|---|---|
| [[Technical Debt]] | List all programs with supplier, price and end date. Update or stop what is no longer supported | No new program without looking at this list |
| [[Software Debt]] | Find the spreadsheet with formulas that everything depends on. Tidy it, keep a copy, or replace it with a ready-made program | No own program for something that you can buy |
| [[Data Debt]] | Make one list of customers, and choose the program where it lives | New customers are entered in one place only |
| [[Knowledge Debt]] | Name the three tasks that only one person can do. A second person does them once, and writes one page | Before a long holiday, somebody else has done the task once |

**First three months:** month 1 the list of programs, month 2 the three tasks, month 3 the list of customers. Then one point each month.

### Medium: 50 to 249 people

The head of IT guards the time, and one person from each department brings in the points. **Time: about one day in every ten of the people who work on systems and data. List: at most fifteen points, three at a time.**

| Kind | First step | Rule against new debt |
|---|---|---|
| [[Technical Debt]] | Draw all systems and connections on one page. Mark what is hard to change, and what loses its support | Each new connection goes on the page |
| [[Software Debt]] | Look where the most faults came from in the past half year. Clean up that part first | Who changes a part leaves it tidier, with a test |
| [[Data Debt]] | Choose the figure that is repaired by hand most often, and solve the cause in the system where it begins | Each shared list has an owner |
| [[Knowledge Debt]] | Make a table of important systems and who knows them. Each needs two names | Write down each larger choice on half a page, with the reason |

**First quarter:** make the four overviews in the first month, then solve three points, and show the management which hours that saved. Every quarter the next three.

### Large: 250 people or more

Each domain has its own list and guards its own time. A small group for the whole organisation watches only over what crosses domains. **Time: a fixed part of the plan of every team, agreed each year. List: ten points for each domain, and five for all together.**

| Kind | First step | Rule against new debt |
|---|---|---|
| [[Technical Debt]] | Sort the systems: renew, keep, leave alone or switch off; see [[Modernisation Alongside New Features]] | Knowingly taken debt has an owner, a reason and an end date |
| [[Software Debt]] | Measure for each team how long a change takes and how many go wrong. Begin with the slowest part that changes often | Automatic checks before a change goes live |
| [[Data Debt]] | Choose one kind of data that crosses domains, such as customer. Name an owner, and solve the differences there | Shared data has a [[Data Contract]] with a minimum quality |
| [[Knowledge Debt]] | Look which important systems hang on one or two people, or on one supplier | Decisions and definitions are kept where everybody can find them |

**First half year:** begin in two domains, not everywhere. Use the first quarter for the lists and one point each, and the second for three points each. Then decide whether other domains follow. Every year, the board sees three figures: hours lost, what was solved, and what was taken on knowingly.

When domains disagree about a shared point, see [[Settling a Disagreement about Shared Data]].

## Inputs

People who do the work each day, the faults and questions of the past half year, and the contracts with their end dates.

## Outputs

One short list with costs and names, a fixed time in the calendar, and one rule for each kind of debt.

## When to Use

- Changes take longer each year, figures are repaired by hand, or work stops when one person is away.

Stop or change the plan when:

- the time was used for something else twice in a row. Then talk about the time, not about the list;
- two rounds saved no hours. Then you chose the wrong points;
- one point turns out to be large. Take it off the list, and use [[Select Modernisation Strategy]] or [[Select Build or Buy]].

The hours, the length of the lists and the order are our own advice. We found no source with proven numbers for each size.
