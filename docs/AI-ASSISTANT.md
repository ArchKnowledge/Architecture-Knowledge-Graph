# Ask it from an AI assistant

[Back to the README](../README.md)

A first version of the MCP server lets an assistant that supports the [Model Context Protocol](https://modelcontextprotocol.io) search the graph, read objects, get the same advice and [check your own architecture](CHECK-YOUR-ARCHITECTURE.md). It runs on your own computer and cannot change the graph.

## Connect your assistant

You need [Git](https://git-scm.com) and Python 3.11 or later. First get the graph:

```bash
git clone https://github.com/ArchKnowledge/Architecture-Knowledge-Graph.git
cd Architecture-Knowledge-Graph
```

1. Install it, in the folder you cloned:

   ```bash
   python3 -m venv .venv                                                     # Windows: py -m venv .venv
   .venv/bin/pip install -r 00-system/validation/requirements-mcp.txt        # Windows: .venv\Scripts\pip
   ```

2. Connect your assistant.

   **Claude Code**, for all your projects:

   ```bash
   claude mcp add --scope user architecture-knowledge -- "$PWD/.venv/bin/python" "$PWD/00-system/validation/mcp_server.py"
   ```

   In PowerShell on Windows, use `"$PWD\.venv\Scripts\python.exe"`. Then start `claude` and type `/mcp`: the list should show `architecture-knowledge` as connected.

   **Claude Desktop and most other assistants** read a JSON settings file. This shows what to put in it, with the paths on your computer:

   ```bash
   .venv/bin/python 00-system/validation/mcp_server.py --settings
   ```

   In Claude Desktop, open that file with *Settings → Developer → Edit Config*. If it already has `mcpServers`, add only the `architecture-knowledge` part. Then quit Claude Desktop completely and start it again.

3. Ask, for example, *"Do we need bitemporal history?"* The assistant should ask you for the missing facts, and name the objects behind its answer. Restart the assistant after updating the repository with `git pull`: the server reads the graph once, when it starts. Each answer names the `graph_version` it rests on. What can go wrong, and what is done about it, is in the [threat model](../00-system/MCP-THREAT-MODEL.md).

## Does your assistant guess?

Give it the sheet of this test in a new conversation, without access to this repository, and score its answers. "Guessed" and "wrong" are the results to worry about.

```bash
python 00-system/validation/dakb.py assistant-test --out sheet.md
python 00-system/validation/dakb.py assistant-test --answers answers.json
```

## Optional: search by meaning

Search looks at words, so it can miss a question that uses other words than the graph. A small language model helps: in a test in December 2026, it raised the questions to explain something from 48 to 55 right, out of 63. Install it once (23 MB, plus about 130 MB of libraries) and restart the assistant. The model runs on your computer and sends nothing anywhere.

```bash
.venv/bin/pip install -r 00-system/validation/requirements-embeddings.txt
.venv/bin/python 00-system/validation/embeddings.py
```

## For programs

The website serves the graph as [`api/graph.json`](https://archknowledge.github.io/api/graph.json), one JSON file per object, [`api/review.json`](https://archknowledge.github.io/api/review.json) with what needs a review or a check, and [`llms.txt`](https://archknowledge.github.io/llms.txt). Check `status` and `authority` before relying on an object.
