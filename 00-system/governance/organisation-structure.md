# Organisation structure

How the ArchKnowledge GitHub organisation is laid out.

**Status: proposed; updated 2026-12-22.** The repository owner decides what is created and when. AI assistants may propose changes to this document, never create repositories or teams on their own initiative.

## Repositories

Three repositories, each with one job (decision of the owner):

| Repository | Visibility | Job | Changed by |
|---|---|---|---|
| `Architecture-Knowledge-Graph` | private, public later | **Knowledge.** Objects, metamodel (`00-system/`), engines, website source. The future MCP server and decision machine are built here too, because they run on the same data and engines. | pull requests |
| `archknowledge.github.io` | public | **Site.** The generated website, served by GitHub Pages. | the deployment workflow only |
| `.github` | public | **Deployment and organisation.** Reusable workflow `deploy-site.yml`, organisation profile, default community files. | pull requests |

```text
Architecture-Knowledge-Graph                .github                         archknowledge.github.io
  publish-site.yml (manual, main) ──calls──► deploy-site.yml ──pushes site──► GitHub Pages
  secret SITE_TOKEN ───────passed to────────►
```

- A new repository needs a job that none of the three can do. Prefer a folder over a repository.
- `SITE_TOKEN` can write to the site repository only. It is passed to `deploy-site.yml` on the `main` branch of `.github`, so `main` there must stay protected: a ruleset that requires a pull request and blocks deletions and force pushes. It must not require the checks of this repository (`schema`, `knowledge`, `links`, `governance`, `build`), because they do not run there and would block every merge.
- `main` of this repository is not protected by GitHub while it is private (`CONTRIBUTING.md`, *Repository setup decisions*).
- The Claude GitHub App cannot create organisation repositories; the owner creates them.

### GitHub descriptions

The text for each repository's *About* field.

| Repository | Description |
|---|---|
| `Architecture-Knowledge-Graph` | A governed, interconnected knowledge graph for data and enterprise architecture: concepts, patterns, decisions, standards, governance, reference architectures and assessments, with a decision engine and validation tooling. |
| `archknowledge.github.io` | Generated website of the Architecture Knowledge Graph. Published automatically; do not edit by hand. *Website:* `https://archknowledge.github.io` |
| `.github` | Deployment workflow, organisation profile and default community files for ArchKnowledge. |

## Teams

None exist yet, and none are needed while one person maintains the organisation. When people join, start with one team per repository role in `roles.yaml` that has members (`maintainers`, `reviewers`, `domain-owners`, `publishers`), and name teams instead of people in `.github/CODEOWNERS`. Split `domain-owners` by group of domains only when it has enough people. Governance roles (data owner, semantic architect and others) are decision rights about knowledge, not repository access; they stay in `roles.yaml`.

## Open questions

- **Two lists of people.** GitHub team membership and the `members` in `roles.yaml` can drift apart. Proposal: teams are the source of truth for repository access, `roles.yaml` for governance decision rights. The repository owner decides.
- **Security contact.** `SECURITY.md` in `.github` needs a reporting channel that does not publish a personal e-mail address.
