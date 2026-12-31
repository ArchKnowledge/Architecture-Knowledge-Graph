# Contributing

Thank you for helping. Every change, by a person or with AI, is a pull request. Computers check its form, and people judge whether it is true.

## Ways to help

You do not need to write knowledge objects to contribute:

- **Report something** that is wrong, unclear or missing: [open an issue](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/new/choose), or use the [feedback form](https://tally.so/r/0QN1YP) without a GitHub account.
- **Add a verified source** to an object that has `sources: []`, following the [source policy](00-system/governance/source-policy.md).
- **Review a draft** in your field. The [review pages](https://archknowledge.github.io/review.html) guide you through a decision and fill in the form for you. For any other object, `python 00-system/validation/dakb.py review-sheet "Bitemporal Data Model"` prints one page with everything to judge: the claims, the sources and, for a decision, example situations and scores. `dakb.py stats` shows what to review first.
- **Pick an issue** labelled [`good first issue`](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/labels/good%20first%20issue) or [`help wanted`](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/labels/help%20wanted). For a larger change, open an issue first, so that nobody does the work twice.

If you are not a member of the organisation, fork the repository and open the pull request from your fork.

**Licence of your contribution.** Contributions are published under the licences in [`LICENSING.md`](LICENSING.md): CC BY 4.0 for knowledge and documentation, Apache 2.0 for code. By opening a pull request you confirm that you have the right to contribute the material on those terms. Do not copy text from standards, books or your employer; describe it in your own words and name the source.

## Make a change

1. **Look first.** Search titles and `aliases`. It is better to extend a page than to write a second one.
2. **Make a branch** from `main`, such as `feature/audit-trail` or `fix/typo-ontology` ([all names](00-system/governance/branching-strategy.md)).
3. **Write.** Begin with a file from `00-system/templates/`, and remove `template_schema` and `template_for`. The file name is the title. Take the next free ID, which never changes afterwards.
4. **Check** on your own computer:
   ```bash
   pip install -r website/requirements.txt -r 00-system/validation/requirements-mcp.txt
   python 00-system/validation/dakb.py check                      # regenerates derived files, then runs everything CI checks
   python 00-system/validation/dakb.py report --base origin/main  # the change report reviewers see
   ```
5. **Open the pull request** with the template, and say whether AI helped. If the report lists warnings, tick the box that you have seen them.

Then:

```text
checks pass  →  merge  →  website          for every change
             later: review by a person  →  approval
```

A maintainer reads a pull request of somebody else before it merges. On the website your page is a draft, until it is approved.

### Rules for the text

- **Never invent a source.** Write `sources: []` and `evidence: []` when nothing is verified. See [what counts as verified](00-system/governance/source-policy.md).
- **Be honest** in `confidence`, `authority` and `epistemic_status`. All fields are in `00-system/metadata/metadata-schema.yaml`.
- **Link precisely**, with a type from `00-system/relationships/relationship-types.yaml`. Store each fact once, and avoid `related-to`. Use `[[Wikilinks]]` in the text.
- **Put questions, scores and rules in the front matter**, not only in the text; `dakb.py index` shows them in the text. Give every score its reason in `because`.
- **With a new or changed decision**, add a situation to `00-system/validation/decision-scenarios.yaml`, and a question in plain words to `25-decision-intelligence/common-questions.yaml`. `dakb.py scenarios --base origin/main` shows which advice changes.
- **When you change `00-system/`**, run `dakb.py generate`, and describe a new rule code in `rules.yaml`.

## Reviews

A person gives the first review of every object; AI assistance never counts as one. A review counts when all of this is true:

- the reviewer is listed under `reviewer` in `00-system/governance/roles.yaml`; only the owner adds people there;
- the owner has accepted it, by merging a pull request that adds it to `evidence`: `{type: review, by: <GitHub name>, date: <day accepted>, version: <version reviewed>, ref: <issue>}`. If the reviewer asked for changes, first make them; `version` is then the version that holds exactly those changes.

The next review is due **two years after the last one was accepted** (owner decision, 2026-12-24). Nothing is due before the first review. A new MINOR or MAJOR version needs a new look earlier, because the content changed. `dakb.py stats` lists what to review first and what is due again. Nothing of this blocks other pull requests.

One review of a decision covers its record, its decision tree and, if the reviewer judged the scores, its scoring model. Add the review to `evidence` of each of these, with that object's own version; a decision whose tree has no review stays on the list of first reviews. The options that it recommends have their own reviews.

A review is not an approval.

## Approval

[How to approve a topic](docs/APPROVE.md) explains it step by step. In short: a person reviews the topic, and a **second person** with the right role decides. Their decision is a file in `00-system/governance/records/`; changing the status alone approves nothing.

## How the repository is run

The settings on GitHub, publishing, and why they are as they are: [repository setup](00-system/governance/repository-setup.md).
