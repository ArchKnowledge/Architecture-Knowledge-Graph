"""Review sheet: one page with which an expert can judge an object without knowing this repository.

    dakb.py review-sheet "Bitemporal Data Model"                 # print it
    dakb.py review-sheet "Select Data Access Model" --out FILE   # a decision comes with its tree, scores and situations

The sheet collects a judgement. It approves nothing and changes nothing: that takes a governance record made
by a person (AR-001, AR-010). `dakb.py stats` shows which objects to review first.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import dakb
import reviews
from advisor import advisable, advise, linked_logic
from coverage import in_decisions
from decision_engine import facts_vocabulary, find_object, option_label, targets
from scenarios import FILE as SCENARIOS

CHECK = "☐ right  ☐ partly  ☐ wrong  ☐ cannot judge"
SKIP = {"Related Decisions", "Related Architecture", "Open Questions", "Decision Logic"}  # links, or treated on their own


def plain(text: str) -> str:
    """Text for someone who reads the sheet outside the repository: links become words."""
    return re.sub(r"\[\[(?:[^\]|]+\|)?([^\]]+)\]\]", r"\1", text)


def sections(d) -> list[tuple[str, str]]:
    body = re.sub(r"<!-- BEGIN GENERATED -->.*?<!-- END GENERATED -->", "", d.body, flags=re.S)
    return [(h.strip(), t.strip()) for h, t in re.findall(r"^## (.+?)\n(.*?)(?=^## |\Z)", body, re.M | re.S)]


def cell(text: object) -> str:
    return plain(str(text)).replace("|", "/").replace("\n", " ")


def sources(d) -> list[str]:
    out = []
    for e in d.meta.get("evidence") or []:
        if isinstance(e, dict) and e.get("type") == "source-check":
            out += [f"- **{cell(e['ref'])}**. {cell(e.get('note', ''))}", "  ☐ the source says this  ☐ partly  ☐ no  ☐ could not open it"]
    links = [f"- {plain(str(s))}" for s in d.meta.get("sources") or []]
    return ["Open each source and look up the place that is named.", "", *out, "", "Where to find them:", "", *links] if links else \
        ["This object has no source. Do you know a good one?", "", "Source: ______"]


def situations(g, d) -> list[dict]:
    """The tested situations of a decision with the advice that the graph gives for them."""
    cases = [s for s in dakb.load_yaml(SCENARIOS)["scenarios"] if s["decision"] == d.meta["id"] and s["expect"].get("options")]
    return [{"situation": s["situation"], "advice": "; or: ".join(a["label"] for a in advise(g, d.stem, s["facts"])["advice"] if a["options"]),
             "because": s.get("because", "")} for s in cases]


def tree_questions(tree) -> list[str]:
    """What a decision tree asks, each question once."""
    vocab = facts_vocabulary()
    return [vocab[f]["question"] for f in dict.fromkeys(n["fact"] for n in tree.meta["decision_logic"]["nodes"].values() if n.get("fact"))]


def logic_parts(g, d) -> list[str]:
    """For a decision: its situations with the advice, the tree's questions, and every score with its reason."""
    logic, out = linked_logic(g, d), []
    if cases := situations(g, d):
        out += ["## Situations", "", "Would you give the same advice?", ""]
        for s in cases:
            out += [f"- {cell(s['situation'])}", f"  **Advice: {cell(s['advice'])}.** {cell(s['because'])}".rstrip(),
                    "  ☐ yes  ☐ it depends on: ______  ☐ no, I would advise: ______"]
        out.append("")
    for t in logic["decision-tree"]:
        out += ["## Questions that lead to the advice", "", "They are asked in this order, and only as far as needed.", "",
                *(f"- {cell(q)}" for q in tree_questions(t)), "", "Is a question missing, unclear or in the wrong place? ______", ""]
    for m in logic["scoring-model"]:
        model = m.meta["scoring_model"]
        out += ["## Scores", "", f"From {model['scale']['min']} (worst) to {model['scale']['max']} (best). Write your own score where you disagree.", "",
                "| Option | Criterion | Score | Reason | Yours |", "|---|---|---|---|---|",
                *(f"| {cell(option_label(o))} | {cell(c['name'])} | {o['scores'][c['id']]} | {cell(o['because'][c['id']])} | |"
                  for o in model["options"] for c in model["criteria"]), ""]
    return out


def sheet(g, d) -> str:
    m = d.meta
    uses = [x.stem for x in advisable(g) if x is not d and any(
        d.stem in targets(o.get("recommends")) for t in linked_logic(g, x)["decision-tree"] for o in t.meta["decision_logic"]["outcomes"].values())]
    weight = [f"It is recommended in: {'; '.join(uses)}."] if uses else ["Advice of the graph rests on it."] if m["id"] in in_decisions(g) else []
    parts = sections(d)
    questions = next((t for h, t in parts if h == "Open Questions"), "")
    out = [f"# Review sheet: {d.stem}", "",
           f"{m['id']}, version {m['version']}, {m['type'].replace('-', ' ')}. Written with AI assistance and not reviewed by a person." if not (last := reviews.last_review(d))
           else f"{m['id']}, version {m['version']}, {m['type'].replace('-', ' ')}. Last reviewed on {last['date']}, version {last['version']}.", "",
           *weight, "", "Tick what fits and write short remarks. \"I cannot judge this\" is a useful answer. You do not have to finish the sheet.", "",
           "Reviewer (optional): ______  Date: ______  Experience with this subject: ______", "",
           "## In short", "", plain(str(m.get("definition") or m.get("summary") or "")), "", CHECK, "", "Remark: ______", "",
           *(logic_parts(g, d) if d.otype == "decision" else []),
           "## Sources", "", *sources(d), "", "## The text", ""]
    for heading, text in parts:
        if heading not in SKIP and text and not text.lower().startswith("none"):
            out += [f"### {heading}", "", plain(text), "", CHECK, "", "Remark: ______", ""]
    if questions:
        out += ["## Open questions", "", "Can you answer one of these?", "", plain(questions), "", "Answer: ______", ""]
    out += ["## Your judgement", "", "- ☐ Good as it is", "- ☐ Good after the changes above", "- ☐ Needs a rewrite, because: ______", "- ☐ Should not be in the graph, because: ______", "",
            "What is missing? ______", "", f"Time spent: ______ minutes. Thank you. Please send this sheet to the maintainer. It approves nothing by itself; it is input for {m['id']}.", ""]
    return "\n".join(out)


def cmd_review_sheet(args) -> int:
    g = dakb.load_docs()
    text = sheet(g, find_object(g, args.object))
    if not args.out:
        print(text)
        return 0
    path = Path(args.out)
    if path.exists():
        sys.exit(f"{path} exists already; it may hold a review. Choose another name.")
    path.write_text(text, encoding="utf-8")
    print(f"written to {path}")
    return 0
