"""Draft decision record from an `advise` result.

    dakb.py advise "Select Historical Data Strategy" --fact ... --adr "drafts/Keep Claims History.md"

The file name becomes the title. The record follows the schema of a decision and holds what the machine
knows: the situation, the options with their downsides, the reasons and the version of the graph. The
decision itself stays open, and so do its approver and its consequences: a person fills those in.
"""
from __future__ import annotations

import datetime as dt
import re
import subprocess
from pathlib import Path

import yaml

import dakb
from decision_engine import UNKNOWN, answer_key, facts_vocabulary, find_object

TO_DO = "_To fill in:"


class PlainDumper(yaml.SafeDumper):
    """Without YAML anchors: `created` and `updated` are the same date object."""
    def ignore_aliases(self, data) -> bool:
        return True


def graph_version() -> str:
    """The commit the advice was made with, and whether files differed from it."""
    def git(*args) -> str:
        r = subprocess.run(["git", *args], cwd=dakb.ROOT, capture_output=True, text=True)
        return r.stdout.strip() if r.returncode == 0 else ""
    commit = git("log", "-1", "--format=%h of %cs")
    if not commit:
        return "Architecture Knowledge Graph, version unknown (not a Git checkout)"
    return f"Architecture Knowledge Graph, commit {commit}" + (", with local changes" if git("status", "--porcelain", "--untracked-files=no") else "")


def section(d, heading: str) -> str:
    m = re.search(rf"^## {re.escape(heading)}[ \t]*\n(.*?)(?=^## |\Z)", d.body, re.M | re.S)
    return m[1].strip() if m else ""


def bullets(items) -> str:
    return "\n".join(f"- {i}" for i in items)


def say(fact: str, value) -> str:
    spec = facts_vocabulary()[fact]
    if value == UNKNOWN:
        return "not known"
    return f"{value} {spec['unit']}" if spec["type"] == "number" else str((spec.get("values") or {}).get(value, answer_key(value)))


def next_id(g) -> str:
    used = [int(m[1]) for d in g.docs if d.is_object and (m := re.fullmatch(r"DA-ADR-(\d+)", str(d.meta.get("id"))))]
    return f"DA-ADR-{max(used, default=0) + 1:04d}"


def advised(a: dict) -> list[str]:
    """The advice, per outcome: its options in order and the answers it depends on."""
    lines = []
    for group in a["advice"]:
        names = ", then ".join(f"[[{o['title']}]]" for o in group["options"]) or "no pattern to choose"
        lines.append(f"- **{group['label']}:** {names}" + (f"; avoid {', '.join(f'''[[{o['title']}]]''' for o in group['avoid'])}" if group["avoid"] else ""))
        lines += [f"  - {'only if' if i == 0 else 'or if'} " + " and ".join(f"\"{s['question']}\" is answered {s['answer']}" for s in needs)
                  for i, needs in enumerate(group["only_if"])]
    return lines


def draft(g, a: dict, title: str, today: dt.date) -> str:
    """The Markdown text of a proposed decision."""
    from advisor import trust_text
    archetype, vocab = find_object(g, a["decision"]["title"]), facts_vocabulary()
    roles = [f"[[{r['title']}]]" for r in a["decided_by"]]
    who = " or ".join(roles) or "a person with the right to decide"
    options = list({o["title"]: o for group in a["advice"] for o in group["options"]}.values())
    open_facts = a["missing_facts"] + [f for f in a["unknown_facts"] if f["changes_advice"]]
    logic = [*{x["from"]["title"]: x["from"] for x in a["advice"]}.values(), *a["reasons"]["rules"], *(c["model"] for c in a["comparison"])]
    used = {o["title"]: find_object(g, o["title"]) for o in [a["decision"], *logic, *options]}
    meta = {"id": next_id(g), "type": "decision", "title": title, "domain": archetype.meta["domain"], "layer": archetype.meta["layer"],
            "status": "proposed", "quality": "draft", "confidence": "low", "epistemic_status": "recommendation",
            "owner": "unassigned", "reviewer": "unassigned", "authority": "unreviewed", "version": "0.1.0",
            "created": today, "updated": today, "review_cycle": "semiannual", "review_date": today + dt.timedelta(days=182),
            "sources": [], "evidence": [], "summary": f"Draft decision for one situation, based on the advice for {archetype.stem}. The decision is still open.",
            "decision_status": "proposed", "specializes": [f"[[{archetype.stem}]]"]}
    if roles:
        meta["decided-by"] = roles

    trade_offs = []
    for o in options:
        trade_offs += [f"**[[{o['title']}]]** ({trust_text(o)})", ""]
        trade_offs += [bullets([*(f"Downside: {x}" for x in o.get("disadvantages") or []), *(f"Risk: {x}" for x in o.get("risks") or [])]) or "- No downsides recorded.", ""]
    for c in a["comparison"]:
        trade_offs += [f"Scores from [[{c['model']['title']}]] ({c['model']['confidence']} confidence): "
                       + ", ".join((f"{r['label']} " if r.get("label") else f"[[{r['title']}]] ") + f"{r['score']}%" for r in c["ranking"]) + ".", ""]
    if a["conflicts"]:
        trade_offs += ["The parts of the knowledge graph do not fully agree:", "", bullets(c["text"] for c in a["conflicts"]), ""]

    state = "" if a["certain"] else (" It depends on answers that are still open; see Assumptions." if a["complete"]
                                     else " It is provisional: not all questions have been answered; see Assumptions.")
    parts = [
        ("Context", [f"{TO_DO} the system, the data and the reason to decide now._", "", "What was said about the situation:", "",
                     bullets(f"{vocab[f]['question']} **{say(f, v)}**" for f, v in a["facts"].items()) or "- Nothing yet.", "",
                     f"The advice below comes from the {graph_version()}, on {today}. It used:", "",
                     bullets(f"[[{n}]] {d.meta['id']}, version {d.meta['version']}" for n, d in used.items())]),
        ("Problem", [section(archetype, "Problem")]),
        ("Options", ["Advised for this situation:", "", *(advised(a) or ["- Nothing yet: the first question is still open."]), "",
                     f"All options of [[{archetype.stem}]]:", "", section(archetype, "Options")]),
        ("Evaluation Criteria", [section(archetype, "Evaluation Criteria"),
                                 *(["", "Weights used for the scores: " + ", ".join(f"{k} {v:g}" for k, v in c["weights"].items()) + "."] if (c := next(iter(a["comparison"]), None)) else [])]),
        ("Trade-offs", trade_offs or ["No options to compare yet."]),
        ("Decision", [f"**Open.** To be decided by {who}.", "", f"The options above are advice.{state}", "",
                      f"{TO_DO} the chosen option, the reason (also when it differs from the advice), who decided and when._"]),
        ("Consequences", [f"{TO_DO} what the chosen option means for this situation. The downsides and risks under Trade-offs are a start._"]),
        ("Assumptions", [bullets([*(f"Still open: {f['question']}" + (f" The answer changes the advice in {f['changes_advice']:.0%} of the situations still possible." if f["changes_advice"] else "")
                                    for f in open_facts),
                                  "The answers under Context are correct.",
                                  *(f"Look at this decision again if the answer to \"{t['question']}\" becomes {t['other_answer']}." for t in a["would_change"])]), *([x] if (x := section(archetype, "Assumptions")) else [])]),
        ("Constraints", [f"{TO_DO} what limits the choice, such as platform, budget, law or skills._", *(["", x] if (x := section(archetype, "Constraints")) else [])]),
        ("Related Architecture", [bullets([f"Decision this is a case of: [[{archetype.stem}]]", *(f"Principle: [[{p['title']}]]" for p in a["reasons"]["principles"])])]),
    ]
    front = yaml.dump(meta, Dumper=PlainDumper, sort_keys=False, allow_unicode=True, width=10**6)
    body = "\n\n".join(f"## {name}\n\n" + re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip() for name, lines in parts)
    return f"---\n{front}---\n\n# {title}\n\n{body}\n"


def write(g, a: dict, target: str) -> str:
    """Write the draft to a new file; the message says what to do with it."""
    path = Path(target).expanduser()
    if path.suffix != ".md" or not path.parent.is_dir():
        raise SystemExit(f"--adr needs the name of a new .md file in an existing folder, not '{target}'")
    text = draft(g, a, path.stem, dt.date.today())
    try:
        with path.open("x", encoding="utf-8") as f:
            f.write(text)
    except FileExistsError:
        raise SystemExit(f"'{target}' already exists; it is not overwritten")
    note = f"DRAFT DECISION  {path}\n  The decision and who takes it are open: fill in the lines that start with \"To fill in\"."
    if path.resolve().is_relative_to(dakb.ROOT):
        note += "\n  This folder is part of the knowledge graph, which is public. Do not commit a decision of a specific organisation here."
    return note
