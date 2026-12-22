# Contributing

The repository is a **governed knowledge graph**. Every change — by a person or with AI assistance — is a pull request that passes automated validation and human governance. A pull request is *a proposed change to the governed Architecture Knowledge Graph*.

## Before you start

- Read *Knowledge Repository Governance* (`16-architecture-governance/`) and the *Governance Lifecycle*.
- Search for existing objects — titles **and** `aliases` — before creating one. Extend and link rather than duplicate (the validator flags likely duplicates).

## Workflow

```text
branch → change → automated validation → review → governance decisions per level → record → merge → publication
```

1. **Branch** from `main`: `feature/<id>-<name>`, `fix/<id>-<name>`, `schema/<change>`, `taxonomy/<change>` or `governance/<change>` (`00-system/governance/branching-strategy.md`).
2. **Create or edit** objects from `00-system/templates/` (remove `template_schema`/`template_for`). Name the file after the title; assign the next free ID for the type prefix; IDs are immutable.
3. Fill every mandatory field of `00-system/metadata/metadata-schema.yaml`. Use `sources: []` and `evidence: []` if nothing is verified — **never invent sources**. Declare `layer`, `authority`, `confidence` and `epistemic_status` honestly.
4. **Link** with precise relationship types from `00-system/relationships/relationship-types.yaml`; store each fact once; avoid `related-to`. Use `[[Wikilinks]]` in the text for readers.
5. **Machine-readable logic** (decision trees, scoring models, rules) goes in front matter; `dakb.py index` renders it into the text.
6. **Check locally:**
   ```bash
   pip install pyyaml markdown
   python 00-system/validation/dakb.py check                      # regenerates derived files, then runs everything CI checks
   python 00-system/validation/dakb.py report --base origin/main  # the change report reviewers see
   ```
7. **Open the pull request** with the template. Tick the acknowledgement box if the report lists warnings. Disclose AI assistance.

## Status changes and approval

- Contributors may move their objects between `draft` and `proposed`. Reviewers move objects to `under-review` and `validated` (evidence required from `validated`).
- **Approval is never a field edit.** Moving an object to `approved`, `published`, `implemented`, `deprecated` or `retired` requires a governance record in `00-system/governance/records/` added in the same pull request, with one decision per governance level required by the object's layers, by members of approver roles (`roles.yaml`, `decision-rights.yaml`) who are neither the proposer nor the owner. Records are append-only.
- Code owners review every pull request (`.github/CODEOWNERS`).

## Changes to `00-system/`

Maintainer review is required. Run `dakb.py generate` after schema or vocabulary changes; keep the test suite green; document new rule codes in `rules.yaml`.

## Repository setup decisions

Decisions about how the repository itself is run, with the reason behind each, so that later contributors (and AI sessions, which do not share memory) do not have to rediscover them. Recorded 2026-09-30; decided by the owner.

- **Branch protection on `main`: a rule, not enforced by GitHub yet.** Checked on 2026-12-22: GitHub does not enforce rulesets on a private repository under the organisation's current plan, and reports `main` as unprotected. Direct pushes, force pushes and merges with failing checks are therefore technically possible. Until that changes, everyone follows the rule by hand: nobody, including admins, pushes to `main` directly, and nothing is merged before the checks `schema`, `knowledge`, `links`, `governance` and `build` are green. `CLAUDE.md` gives AI assistants the same rule, and they merge only when a human explicitly asks. Making the repository public or upgrading the GitHub plan makes enforcement available; the ruleset `protect-main` (restrict deletions, block force pushes, require a pull request, require the five checks, empty bypass list) must then be checked and active. The check names are job names in `ci.yml` and `governance-check.yml`: renaming one means updating the ruleset too.
- **Required approvals: 0, for now.** GitHub does not let anyone approve their own pull request. Pull requests opened with AI assistance are created under the owner's account, and the owner is currently the only code owner, so one required approval would block every merge. When a second reviewer joins, raise required approvals to 1 and turn on *Require review from Code Owners*. Until then the line "Code owners review every pull request" above is a policy, not a technical control.
- **Publishing.** The website is published manually with the `publish-site` workflow, from `main` only. The deployment steps live in the reusable workflow `deploy-site.yml` in `ArchKnowledge/.github`. It pushes only the built site to the public repository `ArchKnowledge/archknowledge.github.io` (GitHub Pages, https://archknowledge.github.io) using the `SITE_TOKEN` secret. The build fails if an object whose lifecycle status is not published (`publish_statuses` in `website/site.config.yaml`) would end up in the output. The ruleset does not cover the site repository; every publish replaces its contents.
- **Feedback goes to a Tally form, not e-mail.** `feedback_url` in `website/site.config.yaml` points to the Tally form *Feedback on the Architecture Knowledge Graph* (https://tally.so/r/0QN1YP). Anyone can respond without an account, whereas GitHub issues need a GitHub account and the knowledge repository is private. A `mailto:` link would publish a personal e-mail address. Each page's link prefills the page ID and title through the form's hidden field `page`. Responses are in the owner's Tally dashboard, and the owner gets an e-mail for each new response. Feedback is input to the review process, never a change by itself.
