# Website

The public website of the Architecture Knowledge Graph: a static site **generated from the knowledge graph** in this repository. No backend, no database, no JavaScript framework.

## Run locally

Requirements: Python 3.9+.

```bash
pip install -r website/requirements.txt     # PyYAML, Markdown
python website/build.py                      # build into website/dist/ and check links
python website/build.py --serve              # build, then serve at http://localhost:8000
```

The build fails if the knowledge graph has blocking validation errors or if any internal link or anchor is broken.

## How it works

```text
repository (Markdown + YAML)          website/src/
        │                              ├── layout.html        page shell (header, nav, footer, SEO meta)
        │ read via 00-system/          ├── pages/*.html       hand-written pages with {{ placeholders }}
        │ validation/dakb.py           └── assets/            CSS, favicon, 20 lines of JS (mobile menu)
        ▼                                      │
   website/build.py ───────────────────────────┘
        │
        ▼
   website/dist/   index, why, knowledge-graph, explore, products, governance, roadmap, 404
                   knowledge/<id>.html   one page per published object (permanent ID URLs)
                   explore/<domain>.html one page per domain
                   sitemap.xml, robots.txt, .nojekyll
```

- **The repository is the source of truth.** Pages about knowledge are generated from the object files; numbers, lists, graphs, the lifecycle and the product tiers are read at build time (`products/*/manifest.yaml` and `products/capabilities.yaml` for products, `commercial/release-management/roadmap.yaml` for the roadmap). Nothing is copied by hand.
- **Commercial boundary.** Only objects whose `publication_tier` is in `publish_tiers` (default: `community`) get pages. Other objects appear at most as a title with a tier tag.
- **Honest status.** Every object page shows its lifecycle status; unapproved objects carry a "Draft knowledge" notice. For the official launch, restrict `publish_statuses` in `site.config.yaml` to approved states.
- **Graph drawings** are SVG computed at build time (deterministic force layout for the home page, radial layout for the example). They work without JavaScript and every node is a link.
- **Private repository.** While `repository_public: false`, the site does not deep-link into repository files (visitors would get 404s); it shows file paths instead and labels the GitHub link "private".
- **Accessible and fast:** semantic HTML, skip link, visible focus, labelled SVGs, light/dark via `prefers-color-scheme`, system fonts (no third-party requests), a small static footprint.

## Search and feedback

- **Search:** `search.html` searches a `search-index.json` generated at build time (published objects, domains, site pages) with ~100 lines of dependency-free JavaScript: every term must match; title, ID and phrase matches rank highest; results show type, domain, ID and a highlighted snippet. Without JavaScript the page points to Explore. Only published (community) content is indexed.
- **Feedback:** a "Send feedback" link in the footer, "Give feedback on this page" on every knowledge page (prefilled with the object's ID and title) and a "tell us" link when a search finds nothing. The destination is `feedback_url` in `site.config.yaml` — currently a Tally form (https://tally.so/r/0QN1YP) that anyone can fill in without an account; responses are in the Tally dashboard. A `{page}` placeholder in the URL is replaced by the page's ID and title, which the form's hidden field `page` puts into its first question. A `mailto:` gets a subject and a structured body (page, kind of feedback, what should change, source); a GitHub issue-form URL is prefilled instead (`.github/ISSUE_TEMPLATE/feedback.yml`, kept for people with repository access); any other URL is used as-is. The build warns while the feedback URL points to issues of a private repository, which public visitors cannot open.

## Configuration — `site.config.yaml`

| Key | Purpose |
|---|---|
| `site_url` | Absolute URL of the published site (canonical links, Open Graph, sitemap): `https://archknowledge.github.io`. |
| `repository_url`, `repository_public` | Repository link and whether deep links are safe. |
| `publish_tiers` | Content tiers rendered as pages. |
| `publish_statuses` | Lifecycle states rendered as pages. |
| `feedback_url` | Destination of all feedback links: a form URL (`{page}` is replaced by the page reference), a GitHub issue form, `mailto:` or any URL. |
| `featured_domains` | The domain cards on the Explore page. |
| `example_object` | The object used for the relationship example. |

## Publish on GitHub Pages

The knowledge repository stays **private**; GitHub Pages on the Free plan only serves public repositories. So the built site — and only the built site — is pushed to a separate **public** repository, `ArchKnowledge/archknowledge.github.io`, which GitHub serves at **https://archknowledge.github.io**.

```text
private: ArchKnowledge/Architecture-Knowledge-Graph          public: ArchKnowledge/archknowledge.github.io
  knowledge + tooling + paid content                           generated HTML/JSON only (community edition)
        │  workflow publish-site (manual)                              │
        └── build → link check → boundary check → push (token) ──────►│──► GitHub Pages → https://archknowledge.github.io
```

The build fails — and nothing is published — if any page, API document, search entry or text of an unpublished (paid) object would end up in the output (`check_boundary()` in `build.py`).

### One-time setup

Everything below can be done in the GitHub website (also from a phone).

1. **Create the public repository** in the ArchKnowledge organisation: name exactly `archknowledge.github.io`, visibility *Public*, tick *Add a README*.
2. **Enable Pages** in that repository: *Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main`, folder `/ (root)` → Save*.
3. **Create a fine-grained access token:** *your profile → Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token*:
   - Resource owner: `ArchKnowledge`
   - Repository access: *Only select repositories* → `archknowledge.github.io`
   - Permissions → Repository permissions → **Contents: Read and write** (nothing else)
   - Expiration: e.g. one year (note the date: publishing stops working when it expires)
4. If the organisation requires approval for fine-grained tokens, approve it: *ArchKnowledge → Settings → Personal access tokens → Pending requests*.
5. **Store the token** in the private repository: *Architecture-Knowledge-Graph → Settings → Secrets and variables → Actions → New repository secret*, name `SITE_TOKEN`, paste the token, save. Do not store it anywhere else.

The token can only read and write the public site repository.

**Alternative: SSH deploy key.** Instead of steps 3–5, generate a key pair on a computer (`ssh-keygen -t ed25519 -C "publish-site" -f site_deploy_key -N ""`), add `site_deploy_key.pub` as a deploy key **with write access** in `archknowledge.github.io` (*Settings → Deploy keys*), store the contents of `site_deploy_key` as secret `SITE_DEPLOY_KEY` in the private repository, and delete both files. Deploy keys do not expire. If both secrets exist, `SITE_TOKEN` is used.

### Publishing

In the private repository: *Actions → publish-site → Run workflow* (branch `main`). The workflow validates the knowledge graph, builds the site, runs the link and boundary checks, and pushes the result; the site is live a few minutes later. Republishing an unchanged site is a no-op. A custom domain can be added later in the public repository's Pages settings (its `CNAME` file is preserved by the workflow).

The `Website` workflow builds and checks the site on every push and pull request without publishing.

## Evolving toward a platform

The site is deliberately a pure function of the repository. Later phases can add, without redesign:

1. **Search** — a JSON index generated next to the pages (from `dakb.py export`).
2. **API** — serve `graph.json` / per-object JSON from the same build; later from a graph store loaded from the export.
3. **Interactive decision trees and assessments** — generated from decision-tree and assessment objects.
4. **Authenticated tiers** — the same generator with a different `publish_tiers`, served behind authentication; the knowledge model does not change.
5. **Incremental builds** — when the graph grows large, build only changed objects; object URLs are permanent IDs, so links remain stable.

## Editing pages

Edit `src/pages/*.html` (front matter: `title`, `description`). Available placeholders are defined in `fragments()` in `build.py`; an unknown placeholder fails the build.
