---
id: DA-ADR-0043
type: decision
title: Use w3id.org for Permanent Addresses
domain: Foundations
layer:
- technical
status: proposed
quality: draft
confidence: medium
epistemic_status: recommendation
owner: unassigned
reviewer: unassigned
authority: unreviewed
version: 0.3.0
created: 2026-12-26
updated: 2026-12-31
sources:
  - "W3C Permanent Identifier Community Group, w3id.org documentation, https://docs.w3id.org/"
  - "W3C, Cool URIs for the Semantic Web, Interest Group Note, 2008, https://www.w3.org/TR/cooluris/"
evidence:
  - {type: source-check, ref: "w3id.org documentation, creating an identifier, content negotiation and FAQ", date: 2026-12-26, note: "Grade A for the service. Supports: a name is requested with a pull request that names a GitHub account; the service only redirects and hosts no files; the target must exist first; names are meant to last for decades and are not deleted once in use. Checked by an AI assistant."}
  - {type: source-check, ref: "Cool URIs for the Semantic Web, section 4", date: 2026-12-26, note: "Grade B. Supports: a thing that is not a document can get an address with a hash, or an address that sends the reader on with status 303 to a document about it. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.3.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good after changes, given on a description of the changes. The exact words of the changes were not shown."}
summary: Register the name archknowledge at w3id.org, so that the addresses of the ontology and of every object keep working when the website moves.
decision_status: proposed
governed-by:
- '[[Knowledge Repository Governance]]'
depends-on:
- '[[Use Markdown and Git as the Initial Knowledge Store]]'
---

# Use w3id.org for Permanent Addresses

## Context

The ontology, the JSON-LD context, the JSON schemas and the RDF export use addresses that start with `https://w3id.org/archknowledge/`. Nobody has registered that name: on 29 December 2026 the list of names had no `archknowledge`.

Until that day the addresses used the name `akg`. That name was never registered. The owner chose the longer name, because w3id.org asks people to avoid a name that can be confused with a well-known organisation, and AKG is also a brand of headphones and microphones.

## Problem

A program that follows such an address finds nothing. Somebody else could still register the name, and then our addresses would lead to their content.

## Options

1. Register `archknowledge` at w3id.org.
2. Use the address of the website, `https://archknowledge.github.io/`.
3. Buy a domain name.

## Evaluation Criteria

Keeps working when the website moves; no costs; little upkeep; no change to identifiers that are already in use.

## Trade-offs

| | 1. w3id.org | 2. Website address | 3. Own domain |
|---|---|---|---|
| When the website moves | change the redirects | every address breaks | change the domain settings |
| Costs | none | none | a yearly fee; the addresses stop when nobody pays |
| Depends on | volunteers of a community group, who approve each change | GitHub, and the name of the organisation there | the registrar |
| Existing identifiers | stay the same | all change | all change |

## Decision

Proposed: option 1. The redirects are ready in `00-system/ontology/w3id.htaccess`:

| Address | A browser gets | A program gets |
|---|---|---|
| `/archknowledge/ontology` | the page about object types and relationships | the ontology, when it asks for Turtle |
| `/archknowledge/object/DA-PAT-0001` | the page of the object | the object as JSON, when it asks for JSON |
| `/archknowledge/context.jsonld`, `/archknowledge/schema/…` | the file | the file |

The owner requested the name on 30 December 2026: https://github.com/perma-id/w3id.org/pull/7706. A person had to do this, because the request makes that person responsible for the name for a long time.

## Consequences

- The website publishes the ontology, the context and the schemas under `api/`. When one of these files moves, the redirects at w3id.org have to change too.
- Object IDs were already permanent. Now their addresses are as well.
- Until the community group accepts the request, the addresses still give "not found". That was the case on 31 December 2026.

## Assumptions

- The community group accepts the name `archknowledge`. It can refuse a name. In that case the addresses have to change before others start to use them.

## Constraints

- w3id.org only redirects. The files stay on the website.

## Related Architecture

- [[Select Identifier Strategy]]
- `00-system/ontology/w3id.htaccess`

## Open Questions

- Who will be the second contact person at w3id.org, so that the addresses do not depend on one person?
