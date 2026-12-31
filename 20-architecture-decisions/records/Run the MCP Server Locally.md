---
id: DA-ADR-0035
type: decision
title: Run the MCP Server Locally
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
version: 0.1.0
created: 2026-12-24
updated: 2026-12-31
sources:
- Model Context Protocol, Security best practices, https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices
- Model Context Protocol, The MCP Registry, https://modelcontextprotocol.io/registry/about
evidence:
  - {type: source-check, ref: "Model Context Protocol, Security best practices, local servers", date: 2026-12-24, note: "Grade A for the protocol. Supports: a server on your own computer has your rights, and standard input and output limits access to the assistant that started it. Checked by an AI assistant."}
  - {type: source-check, ref: "Model Context Protocol, The MCP Registry, trust and security", date: 2026-12-24, note: "Grade A for the registry. Supports: a server is listed under a proven GitHub account or web address, and checking the code is left to the package registries. Checked by an AI assistant."}
  - {type: review, by: DaLuSt, date: 2026-12-31, version: 0.1.0, ref: "https://github.com/ArchKnowledge/Architecture-Knowledge-Graph/issues/266", note: "Prepared by an AI assistant. Verdict: good, given on a description. Whether the reviewer read the whole page was not asked."}
summary: Let people run the read-only MCP server from their own copy of the repository, and offer a package or an online server only when people ask for it and somebody can maintain it.
decision_status: proposed
governed-by:
- '[[Knowledge Repository Governance]]'
depends-on:
- '[[Use Markdown and Git as the Initial Knowledge Store]]'
related-to:
- '[[Search by Keyword Before Adding Embeddings]]'
---

# Run the MCP Server Locally

## Context

The MCP server lets an AI assistant ask the graph for advice. One person maintains this project in their own time. It is not known yet how many people want to use the server.

## Problem

How do people get the MCP server, and how do they know which version of the graph an answer rests on?

## Options

1. A copy of the repository, on the computer of the user.
2. A package that one command installs, listed in the MCP Registry.
3. An online server that everybody can call.

## Evaluation Criteria

Easy to start; no leak of what people ask; little upkeep; safe against abuse; content up to date.

## Trade-offs

| | 1. Copy | 2. Package | 3. Online |
|---|---|---|---|
| To start | Git, Python and a few commands | one command | a web address |
| What people ask | stays on their computer | stays on their computer | passes the server |
| Upkeep | none extra | a release for each version of the content | a server that is always on, with updates, limits and monitoring |
| Abuse | only by the user's own assistant | the same, and somebody could take over the package | anybody on the internet |
| Up to date | after `git pull` | after a new release and an update | always |

The content is public, so an online server needs no login to protect it. It does need limits on use, and a promise about what is kept of the questions.

## Decision

Proposed: option 1 now. Every answer names the `graph_version`, a date with a fingerprint of all objects. Move to option 2 when several people say that the copy is what stops them. Consider option 3 only when somebody can maintain it, and after these are in place:

- a limit per caller and a maximum time per question;
- no questions in the logs, or a clear statement of what is kept and how long;
- automatic updates of the libraries, and a way to stop the server quickly;
- a new look at the threat model by a security specialist.

## Consequences

- People without Git or Python cannot use the server yet. They can use the advice pages on the website.
- A copy can be behind. The `graph_version` shows it, but does not update it.

## Assumptions

- The first users are architects and developers who can run a few commands.

## Constraints

- The server stays read-only; see approval rule AR-010.

## Related Architecture

- [[Use Markdown and Git as the Initial Knowledge Store]]
- `00-system/MCP-THREAT-MODEL.md`

## Open Questions

- What do real users need? Their experience decides between staying with option 1 and making a package.
- When does the project get numbered releases? The `graph_version` could then name the release as well.
