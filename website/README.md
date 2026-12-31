# Website

The public website of the Architecture Knowledge Graph: a static site **generated from the knowledge graph** in this repository. No backend, no database, no JavaScript framework.

## Run locally

Requirements: Python 3.11 or later.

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
        │ validation/dakb.py           └── assets/            CSS, favicon, small scripts (menu, search, decide)
        ▼                                      │
   website/build.py ───────────────────────────┘
        │
        ▼
   website/dist/   index, why, knowledge-graph, explore, decide, governance, roadmap, search, 404
                   knowledge/<id>.html   one page per published object (permanent ID URLs)
                   explore/<domain>.html one page per domain
                   decide/<id>.html      one interactive page per decision with a tree
                   api/                  the same data as JSON (graph, objects, decisions), and review.json:
                                         what needs a review or a check
                   sitemap.xml, robots.txt, .nojekyll
```

- **The repository is the source of truth.** Pages about knowledge are generated from the object files; numbers, lists, graphs, the lifecycle and the roadmap (`00-system/roadmap.yaml`) are read at build time. Nothing is copied by hand.
- **Published or not.** Only objects whose lifecycle status is in `publish_statuses` get pages. Other objects (`draft`, `rejected`, `retired`) appear at most as a title with a status tag, and the build fails if any of their text ends up in the output (`check_publication()`).
- **Honest status.** Every object page shows its lifecycle status; unapproved objects carry a "Draft knowledge" notice. For the official launch, restrict `publish_statuses` in `site.config.yaml` to approved states.
- **Graph drawings** are SVG computed at build time (deterministic force layout for the home page, radial layout for the example). They work without JavaScript and every node is a link.
- **Repository links.** The site links to files in the public repository. If the repository is ever private, set `repository_public: false`: the site then shows file paths instead of links (visitors would get 404s) and labels the GitHub link "private".
- **Accessible and fast:** semantic HTML, skip link, visible focus, labelled SVGs, light/dark via `prefers-color-scheme`, system fonts (no third-party requests), a small static footprint.

## Decision pages

`decide/<id>.html` asks the questions of one decision tree and shows the options with their downsides and trust. `assets/decide.js` runs the tree in the browser from JSON that the build takes from the decision engine. A test runs the script (with Node) for every combination of answers and compares the result with `decision_engine.py`; if you change `explore` or `combine` in one, change the other too. The answers are in the address after `#`, so a result can be shared as a link and is never sent to the server. Without JavaScript the page shows the whole tree as text. The pages follow the tree only; rules and scoring models are applied by `dakb.py advise` and the MCP server.

After the advice, the page compares the options with the scoring model of the decision. The visitor says per criterion whether it counts double, normally or not at all. The tree keeps the last word: when another option scores higher, the page says so, and the advice stays the same. The choices are in the address after `#`, as `weight.<criterion>=0` or `2`, so a link keeps them. A second test compares `compare` and `disagreements` with the Python engine.

At the end, *Take it with you* gives the answers, the advice and the comparison as a draft decision record in Markdown, to copy or download. `record` in `decide.js` makes it in the browser, so nothing is sent. The decision itself stays open. It is a shorter version of what `dakb.py advise --adr` writes, with links to the website instead of links inside the graph.

The Decide page and the home page start with questions in plain words, from `25-decision-intelligence/common-questions.yaml`. Search uses the same list. Every decision with a tree needs a question there; the checks say so when one is missing.

## Search and feedback

- **Search:** `search.html` finds topics for a question in ordinary words, with the same ranking as the MCP server. The build writes `search-index.json` (published objects, domains, site pages) and `search-words.json` (the weight of every word per object, from `00-system/validation/search.py`); `assets/search.js` adds them up in the browser, without dependencies. It also says which words no topic mentions. A test compares both searches on all questions of `question-set.yaml`. Without JavaScript the page points to Explore. Only published content is indexed.
- **Feedback:** a "Send feedback" link in the footer, "Give feedback on this page" on every knowledge page (prefilled with the object's ID and title) and a "tell us" link when a search finds nothing. The destination is `feedback_url` in `site.config.yaml` — currently a Tally form (https://tally.so/r/0QN1YP) that anyone can fill in without an account; responses are in the Tally dashboard. A `{page}` placeholder in the URL is replaced by the page's ID and title, which the form's hidden field `page` puts into its first question. A `mailto:` gets a subject and a structured body (page, kind of feedback, what should change, source); a GitHub issue-form URL is prefilled instead (`.github/ISSUE_TEMPLATE/feedback.yml`); any other URL is used as-is. The build warns while the feedback URL points to issues of a private repository, which public visitors cannot open.

## Privacy and licence

The privacy page is generated from `PRIVACY.md` in the repository root, so there is one text to maintain. Update it when the site starts to use anything that touches visitors' data: another form, analytics, a font or script from another domain, an account. The footer, `llms.txt` and `api/graph.json` name the licence, and `LICENSE` is copied into the output.

## Configuration — `site.config.yaml`

| Key | Purpose |
|---|---|
| `site_url` | Absolute URL of the published site (canonical links, Open Graph, sitemap): `https://archknowledge.github.io`. |
| `repository_url`, `repository_public` | Repository link and whether deep links are safe. |
| `publish_statuses` | Lifecycle states rendered as pages. |
| `feedback_url` | Destination of all feedback links: a form URL (`{page}` is replaced by the page reference), a GitHub issue form, `mailto:` or any URL. |
| `featured_domains` | The domain cards on the Explore page. |
| `example_object` | The object used for the relationship example. |

## Publish on GitHub Pages

The built site — and only the built site — is pushed to a separate repository, `ArchKnowledge/archknowledge.github.io`, which GitHub Pages serves at **https://archknowledge.github.io**. That keeps generated files out of the knowledge repository.

```text
ArchKnowledge/Architecture-Knowledge-Graph                   ArchKnowledge/archknowledge.github.io
  knowledge + engines + website source                         generated HTML/JSON only
        │  workflow publish-site (after each merge)                     │
        │  calls deploy-site.yml in ArchKnowledge/.github              │
        └── validate → build → link and publication check → push ────►│──► GitHub Pages → https://archknowledge.github.io
```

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
5. **Store the token** in the knowledge repository: *Architecture-Knowledge-Graph → Settings → Secrets and variables → Actions → New repository secret*, name `SITE_TOKEN`, paste the token, save. Do not store it anywhere else.

The token can only read and write the public site repository.

**Alternative: SSH deploy key.** Instead of steps 3–5, generate a key pair on a computer (`ssh-keygen -t ed25519 -C "publish-site" -f site_deploy_key -N ""`), add `site_deploy_key.pub` as a deploy key **with write access** in `archknowledge.github.io` (*Settings → Deploy keys*), store the contents of `site_deploy_key` as secret `SITE_DEPLOY_KEY` in the knowledge repository, and delete both files. Deploy keys do not expire. If both secrets exist, `SITE_TOKEN` is used.

### Publishing

Publishing happens by itself: every merge into `main` starts the workflow `publish-site`. To publish by hand, for example after renewing the token: *Actions → publish-site → Run workflow* (branch `main`). The workflow validates the knowledge graph, builds the site, runs the link and publication checks, and pushes the result; the site is live a few minutes later. Republishing an unchanged site is a no-op. A custom domain can be added later in the public repository's Pages settings (its `CNAME` file is preserved by the workflow).

The `build` job of the `ci` workflow builds and checks the site on every pull request without publishing.

## Next steps

Interactive assessments generated from the same objects, and incremental builds when the graph grows large. Object URLs are permanent IDs, so links remain stable. See the issues labelled `website`.

## Editing pages

Edit `src/pages/*.html` (front matter: `title`, `description`). Available placeholders are defined in `fragments()` in `build.py`; an unknown placeholder fails the build.
