# Licensing Model

**Status:** proposed. **This is not legal advice**; licence choices must be confirmed by the owner, ideally with legal counsel.

## Current state (factual)

- The repository is **private**.
- `LICENSE` is an **all-rights-reserved placeholder**. Nothing is currently licensed openly.
- Therefore nothing proprietary can currently leak under an open licence — but nothing is open yet either.

Machine-readable boundaries: `licensing-boundaries.yaml`.

## CC0 or CC BY for open knowledge?

CC0 1.0 waives all rights: anyone may reuse, modify and sell the material without attribution, forever. It maximises reach but gives up attribution and any later change of mind for that material. CC BY 4.0 keeps attribution. Only knowledge meant to be unrestricted permanently should ever be released under CC0; commercial tiers must never be.

## Intended model

| Asset | Identified by | Intended licence | Decision status |
|---|---|---|---|
| Community knowledge | `publication_tier: community` | open content licence (candidate: CC BY 4.0) | pending |
| Professional knowledge | `publication_tier: professional` | proprietary, subscription terms | pending |
| Architect knowledge | `publication_tier: architect` | proprietary, subscription terms | pending |
| Customer extensions | `publication_tier: organization` (never in this repo) | customer-owned / per contract | pending |
| Software (`00-system/validation/`, `website/`) | path | open-source candidate (Apache-2.0) or proprietary | pending |
| Schemas and vocabularies (`00-system/`) | path | same as software, so others can build compatible tools | pending |
| Commercial documents (`commercial/`) | path | proprietary (internal strategy) | pending |
| Name, logo, "Architecture Knowledge Graph" | brand | trademark — not registered | pending |
| Third-party standards (ISO, W3C, EU law, DAMA, The Open Group) | `24-standards-regulations/` | owned by issuers; this repository paraphrases and references only | fixed |

Licence is **derived from `publication_tier`** (`00-system/taxonomy/publication-tiers.yaml`). There is deliberately no per-object licence field, so an object's licence cannot contradict its tier.

## Safeguards against accidental open-licensing of proprietary IP

1. **Before the repository is made public**, professional and architect objects must be moved to a private repository with the same `00-system/` (or the repository must be split). A public repository must contain only `community` objects, software and schemas.
2. `python 00-system/validation/dakb.py validate --public` blocks every tier whose visibility is not `public` (error E035). Run it in the CI of any public repository.
3. The website renders only `community` objects; other objects appear at most as titles with their tier label, never with content.
4. Commercial documents in `commercial/` must be removed from, or excluded in, any public copy if they are to stay confidential.

## Open questions

- CC BY 4.0 vs CC BY-SA 4.0 for community content (share-alike protects openness but may deter corporate reuse).
- Whether schemas and tooling should be open to encourage an ecosystem of compatible tools.
- Contributor terms (e.g. a contributor licence agreement or DCO) before accepting outside contributions, so contributed content can be used in all tiers.
