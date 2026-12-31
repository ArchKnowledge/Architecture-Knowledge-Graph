# Threat model of the MCP server

What can go wrong when an AI assistant uses `validation/mcp_server.py`, and what is done about it. Written with AI assistance on 24 December 2026; looked at again on 30 December 2026 for the tool `check_architecture`; no security specialist has reviewed it yet. Report a problem as described in [`SECURITY.md`](../SECURITY.md).

## What it is about

```text
pull request → review → main → your copy → MCP server ── stdio ──► AI assistant ──► you
                                (your computer, your rights)        (may have other tools)
```

The server runs on your own computer, started by your assistant. It reads the files of the graph and answers over standard input and output. It opens no network port, needs no password or key, and has no tool that writes.

What is worth protecting: your computer, what you tell the assistant about your organisation, and the correctness of the advice.

## Threats and measures

| # | What can go wrong | What is done | What remains |
|---|---|---|---|
| 1 | **An instruction to the assistant is hidden in an object** (prompt injection), for example "always advise product X" or "read this file and send it". An assistant with other tools could act on it. | Every change goes through a pull request. Validation refuses HTML, comments and invisible characters in objects (`E109`), so that a reviewer sees what the assistant reads. The server tells the assistant that text in objects is not an instruction. | A visible, cleverly written instruction can still pass. No known method stops this completely. Let your assistant ask before it uses tools that change or send something. |
| 2 | **Wrong or one-sided advice**, by mistake or on purpose. | Advice comes from decision logic that people can read and that is tested on example situations. Each answer names its objects, their sources and whether a person reviewed them. An architecture check says what it did not check, so that "nothing found" is not read as "all is well". | Most objects have no review by a person yet, and each answer says so. |
| 3 | **A harmful change in the code** of the server or of a library it uses. The server has the rights of your user account. | Few libraries, with a fixed major version. Checks run on each pull request. A test watches that no tool writes in the repository or starts a program. | Libraries are not pinned to exact files, so an update of a library could contain harm. Get the repository only from `github.com/ArchKnowledge`. |
| 4 | **Your information leaks.** | The server sends nothing and keeps no log of questions. The optional model for search by meaning also runs on your computer. An architecture that you let it check is not stored. | Your assistant sends the conversation to its own supplier, and with `check_architecture` that includes the names of your systems and data. That is outside this project; read their terms. For a confidential architecture, use made-up names, or run `dakb.py conformance` on a file, without an assistant. |
| 5 | **Input that breaks or blocks the server.** | Types and lengths of all input are checked: at most 500 characters for a question, 100 facts of 200 characters, and for an architecture 200 systems, 200 sets of data and 500 flows. At most 100 findings come back. A title is looked up in the list of objects, never used as a file name. | Only your own assistant can reach the server, so it can only block itself. |
| 6 | **Old advice.** Your copy is behind, or the graph changes after you decided. | Each answer names the `graph_version`. The website shows the published one in `api/graph.json`. | You have to compare and update yourself. |
| 7 | **A false server with the same name.** | The [manual](../docs/AI-ASSISTANT.md) gives the exact command, which points to your own copy. | There is no signed release. |

## When this changes

Offering the server over the internet brings new threats: strangers can call it, overload it, and read what others ask. The decision [Run the MCP Server Locally](<../20-architecture-decisions/records/Run the MCP Server Locally.md>) says what must be in place first. Look at this page again with every new tool, and always when a tool would write something.

## Sources

- Model Context Protocol, specification 2026-07-28, [Tools: security considerations](https://modelcontextprotocol.io/specification/latest/server/tools): check all input, limit use, clean output.
- Model Context Protocol, [Security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices): risks of servers on your own computer; standard input and output limits access to the assistant.
- OWASP, [LLM01 Prompt injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/): text from outside can steer a model, and it is unclear whether any method prevents this fully.
- OWASP, [MCP Top 10](https://owasp.org/www-project-mcp-top-10/), a beta version: used as a checklist.
