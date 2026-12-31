# Contributing

The repository is a **governed knowledge graph**. Every change — by a person or with AI assistance — is a pull request that passes automated validation and human governance. A pull request is *a proposed change to the governed Architecture Knowledge Graph*.

## Ways to help

You do not need to write knowledge objects to contribute:

- **Report something** that is wrong, unclear or missing: [open an issue](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/new/choose), or use the [feedback form](https://tally.so/r/0QN1YP) without a GitHub account.
- **Add a verified source** to an object that has `sources: []`, following the [source policy](00-system/governance/source-policy.md).
- **Review a draft** in your field. The [review pages](https://archknowledge.github.io/review.html) guide you through a decision and fill in the form for you. For any other object, `python 00-system/validation/dakb.py review-sheet "Bitemporal Data Model"` prints one page with everything to judge: the claims, the sources and, for a decision, example situations and scores. `dakb.py stats` shows what to review first.
- **Pick an issue** labelled [`good first issue`](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/labels/good%20first%20issue) or [`help wanted`](https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/labels/help%20wanted). For a larger change, open an issue first, so that nobody does the work twice.

If you are not a member of the organisation, fork the repository and open the pull request from your fork.

**Licence of your contribution.** Contributions are published under the licences in [`LICENSING.md`](LICENSING.md): CC BY 4.0 for knowledge and documentation, Apache 2.0 for code. By opening a pull request you confirm that you have the right to contribute the material on those terms. Do not copy text from standards, books or your employer; describe it in your own words and name the source.

## Before you start

- Read *Knowledge Repository Governance* (`16-architecture-governance/`) and the *Governance Lifecycle*.
- Add a question to `25-decision-intelligence/common-questions.yaml` when you add a decision, or when somebody asks one that is not there yet: it leads people from their own words to the answer.
- Search for existing objects — titles **and** `aliases` — before creating one. Extend and link rather than duplicate (the validator flags likely duplicates).

## Workflow

```text
branch → change → automated validation → review → governance decisions per level → record → merge → publication
```

1. **Branch** from `main`: `feature/<id>-<name>`, `fix/<id>-<name>`, `schema/<change>`, `taxonomy/<change>` or `governance/<change>` (`00-system/governance/branching-strategy.md`).
2. **Create or edit** objects from `00-system/templates/` (remove `template_schema`/`template_for`). Name the file after the title; assign the next free ID for the type prefix; IDs are immutable.
3. Fill every mandatory field of `00-system/metadata/metadata-schema.yaml`. Use `sources: []` and `evidence: []` if nothing is verified — **never invent sources**. What counts as verified: `00-system/governance/source-policy.md`. Declare `layer`, `authority`, `confidence` and `epistemic_status` honestly.
4. **Link** with precise relationship types from `00-system/relationships/relationship-types.yaml`; store each fact once; avoid `related-to`. Use `[[Wikilinks]]` in the text for readers.
5. **Machine-readable logic** (decision trees, scoring models, rules) goes in front matter; `dakb.py index` renders it into the text. Give every score its reason in `because`. If you change the logic, add or adjust a situation in `00-system/validation/decision-scenarios.yaml`; `dakb.py scenarios --base origin/main` shows which advice changes.
6. **Check locally:**
   ```bash
   pip install -r website/requirements.txt -r 00-system/validation/requirements-mcp.txt
   python 00-system/validation/dakb.py check                      # regenerates derived files, then runs everything CI checks
   python 00-system/validation/dakb.py report --base origin/main  # the change report reviewers see
   ```
7. **Open the pull request** with the template. Tick the acknowledgement box if the report lists warnings. Disclose AI assistance.

## Status changes and approval

- Contributors may move their objects between `draft` and `proposed`. Reviewers move objects to `under-review` and `validated` (evidence required from `validated`).
- **Approval is never a field edit.** Moving an object to `approved`, `published`, `implemented`, `deprecated` or `retired` requires a governance record in `00-system/governance/records/` added in the same pull request, with one decision per governance level required by the object's layers, by members of approver roles (`roles.yaml`, `decision-rights.yaml`) who are neither the proposer nor the owner. Records are append-only.
- A maintainer reads every pull request from a contributor before it merges. A review by a code owner (`.github/CODEOWNERS`) is not required for now; see *Repository setup decisions*.

## Reviews

A person gives the first review of every object; AI assistance never counts as one. A review counts when all of this is true:

- the reviewer is listed under `reviewer` in `00-system/governance/roles.yaml`; only the owner adds people there;
- the owner has accepted it, by merging a pull request that adds it to `evidence`: `{type: review, by: <GitHub name>, date: <day accepted>, version: <version reviewed>, ref: <issue>}`. If the reviewer asked for changes, first make them; `version` is then the version that holds exactly those changes.

The next review is due **two years after the last one was accepted** (owner decision, 2026-12-24). Nothing is due before the first review. A new MINOR or MAJOR version needs a new look earlier, because the content changed. `dakb.py stats` lists what to review first and what is due again. Nothing of this blocks other pull requests.

One review of a decision covers its record, its decision tree and, if the reviewer judged the scores, its scoring model. Add the review to `evidence` of each of these, with that object's own version; a decision whose tree has no review stays on the list of first reviews. The options that it recommends have their own reviews.

A review is not an approval. Approval needs a governance record.

## Changes to `00-system/`

A maintainer reads your change before it merges. Run `dakb.py generate` after schema or vocabulary changes; keep the test suite green; document new rule codes in `rules.yaml`.

## Repository setup decisions

Decisions about how the repository itself is run, with the reason behind each, so that later contributors (and AI sessions, which do not share memory) do not have to rediscover them. Recorded 2026-09-30; decided by the owner.

- **Branch protection on `main`.** Nobody, including admins, pushes to `main` directly, and nothing is merged before the checks `schema`, `knowledge`, `links`, `governance` and `build` are green. The GitHub ruleset `protect-main` (Settings → Rules → Rulesets) is meant to enforce this: restrict deletions, block force pushes, require a pull request, require the five checks, empty bypass list. On the organisation's current plan GitHub enforces rulesets **only while the repository is public**; found on 2026-12-22, when `main` of the then private repository turned out to be unprotected. Check that the ruleset is active after every change of visibility or plan. The check names are job names in `ci.yml` and `governance-check.yml`: renaming one means updating the ruleset too. `CLAUDE.md` gives AI assistants the same rule.
- **Auto-merge when all checks pass** (owner decisions, 2026-12-22 and 2026-12-24). GitHub's *Allow auto-merge* setting is on, and AI assistants turn auto-merge on for every pull request they open, whatever it changes. `CLAUDE.md` names the one exception: a pull request where the merge itself is the owner's approval, such as accepting a review or naming a reviewer. Checks prove that a change is well-formed, not that it is true. Auto-merged objects therefore stay `proposed` and `unreviewed`, and the website shows them as drafts. A pull request from a contributor is never auto-merged before a maintainer has read it. The `.github` repository has no checks, so nothing is auto-merged there.
- **Required approvals: 0, for now.** GitHub does not let anyone approve their own pull request. Pull requests opened with AI assistance are created under the owner's account, and the owner is currently the only code owner, so one required approval would block every merge. When a second reviewer joins, raise required approvals to 1 and turn on *Require review from Code Owners*. Rule AR-008 in `approval-rules.yaml` says the same (owner decision, 2026-12-31).
- **Publishing.** The website is published by the `publish-site` workflow after every merge into `main` (owner decision, 2026-12-24), and never from another branch. It can also be started by hand. The deployment steps live in the reusable workflow `deploy-site.yml` in `ArchKnowledge/.github`. It pushes only the built site to the public repository `ArchKnowledge/archknowledge.github.io` (GitHub Pages, https://archknowledge.github.io) using the `SITE_TOKEN` secret. The build fails if an object whose lifecycle status is not published (`publish_statuses` in `website/site.config.yaml`) would end up in the output. The ruleset does not cover the site repository; every publish replaces its contents.
- **Feedback goes to a Tally form, not e-mail.** `feedback_url` in `website/site.config.yaml` points to the Tally form *Feedback on the Architecture Knowledge Graph* (https://tally.so/r/0QN1YP). Anyone can respond without an account, whereas GitHub issues need a GitHub account. A `mailto:` link would publish a personal e-mail address. Each page's link prefills the page ID and title through the form's hidden field `page`. Responses are in the owner's Tally dashboard, and the owner gets an e-mail for each new response. Feedback is input to the review process, never a change by itself.
