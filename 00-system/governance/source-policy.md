# Source policy

This policy is in force from the moment the owner merges it into `main`. It says when a source may be listed in `sources`, how strong it is, and what "verified" means.

## Verified

A source is **verified for one claim**, never for a whole object. All four must be true:

1. Someone opened the source itself, not a search result, a summary or a memory of it.
2. They found the passage (section, article, page or heading).
3. The passage says what the object says. If it covers only part, the note says which part.
4. The check is recorded in `evidence`, with its date.

An AI assistant may do and record the check, and says so in the note. A person repeats it before the object becomes `validated`. If a source cannot be opened, it is not verified. If nothing is verified, keep `sources: []`.

## Grade

Grade the source **for the claim**. Take the first row that fits.

| Grade | The source is | Example |
|---|---|---|
| **A** | The origin of the fact: the law, the standard, or the maker describing its own product or method | GDPR for a duty in the GDPR; Microsoft for how SQL Server behaves |
| **B** | Checked by others before publication: a peer-reviewed or edited paper, a book from a publisher, a publication by a standards or government body | A journal paper on temporal tables |
| **C** | A named, accountable author or organisation, with nobody else checking | An expert's blog; a vendor on a subject wider than its product |
| **–** | Anything else: anonymous, undated, AI-generated, or copied from elsewhere | Not a source. Use it only to find a better one |

The same page can be A for one claim and C for another. A shared word is not support: check that the source means the same thing.

## Minimum per kind of object

| Object | Needs |
|---|---|
| Standard, regulation | A, from the publisher. Never replace a law's text by someone's explanation of it |
| Technology | A, with product version or page date |
| Concept (definition) | A or B |
| Pattern, anti-pattern, method, reference architecture | A or B, or two independent C |
| Principle, control, decision, assessment, governance | None for the recommendation itself, which is this knowledge base's own. Facts used to justify it need A or B, or two independent C |

`confidence: high` requires this minimum to be met for the definition or the central claim.

## How to write it

```yaml
sources:
  - "Kulkarni & Michels, Temporal features in SQL:2011, SIGMOD Record 41(3), 2012, https://sigmodrecord.org/publications/sigmodRecord/1209/pdfs/07.industry.kulkarni.pdf"
evidence:
  - {type: source-check, ref: "Kulkarni & Michels 2012, section 2", date: 2026-12-22, note: "Grade B. Supports: the definitions of valid time and transaction time. Checked by an AI assistant."}
```

- **Paid standards.** Give number, year and clause, and link the publisher's catalogue page. Describe in your own words; never copy text, tables or figures. Someone who read only the catalogue page can verify title, edition and scope, not the requirements.
- **Links that disappear.** Prefer a DOI or a permanent address. For any other web page, save a copy in a public web archive and put that address in the note. A weekly check reports addresses that no longer work (`dakb.py links`). If a link breaks, use the archived copy. If there is none, the source is no longer verified: find another or remove it.
- **Newer editions.** A weekly check reports a newer edition, a replacement or a withdrawal (`dakb.py revisit`), only for W3C, RFCs, arXiv and articles with a DOI. Read what changed, and record that as a new `source-check` with its date, also when the topic stays as it is. For laws, ISO standards, guidelines and product pages, somebody has to look.
- **Disagreement.** If two reviewers differ, the lower grade counts until they agree. If two sources differ, name both under *Open Questions*.

## Why it works this way

- Fixed criteria help reviewers agree. In a study of GRADE, the medical method, agreement between two raters rose from about 0.3 to about 0.7 ([Mustafa et al. 2013](https://doi.org/10.1016/j.jclinepi.2013.02.004), abstract read). GRADE rates bodies of medical evidence, so this is an analogy, not proof that this scale works.
- The grades simplify two questions from software engineering research: how well is the author's expertise known, and who controls what is published ([Garousi, Felderer & Mäntylä 2019](https://arxiv.org/abs/1707.02553), figure 1 and table 7).
- One in five science, technology and medicine articles studied had web references that could no longer be revisited ([Klein et al. 2014](https://doi.org/10.1371/journal.pone.0115253)).
