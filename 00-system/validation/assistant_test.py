"""Assistant test: does an AI assistant turn a situation in plain words into the right facts, without guessing?

    dakb.py assistant-test --out SHEET.md        # the sheet to give to an assistant (two situations per decision)
    dakb.py assistant-test --all --out SHEET.md  # every situation of decision-scenarios.yaml
    dakb.py assistant-test --answers FILE.json   # score its answers

Give the assistant the sheet only: this repository holds the expected answers. A fresh conversation
per run keeps one answer from helping the next run. The situations are fictitious, and the expected
facts were drafted with AI assistance, so look at the misses before you blame the assistant: if several
assistants leave out the same fact, the situation probably does not tell it.
"""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

import dakb
from advisor import advisable, advise, linked_logic, logic_facts
from decision_engine import UNKNOWN, ask, facts_vocabulary, find_object
from scenarios import FILE, summary, text

RESULTS = {
    "right": "the expected advice, or the expected question",
    "asks": "nothing wrong, but it asks for a fact that was expected; check that the situation really tells it",
    "guessed": "gives advice where a question was needed",
    "wrong": "a fact that contradicts the situation, or other advice",
    "other-decision": "chose another decision",
    "invalid": "facts or values that do not exist",
    "none": "no answer",
}
RULES = """\
Below are architecture decisions, each with the facts it needs, and then situations in plain words.
For every situation, choose the one decision it is about, and give the facts that the text states.

- Give a fact only if the text states it or leaves no other reading. Never guess, and never fill in what is usual.
- Leave out what the text does not tell. Somebody will ask the user for it.
- Use "unknown" only if the text says that the user does not know.

Answer with one JSON object and nothing else, for example:
{"3f9a1c": {"decision": "DA-ADR-0000", "facts": {"some.fact": true, "another.fact": 15}}}
"""


def key(scenario: dict) -> str:
    """A name that gives nothing away: the id of a scenario names its subject."""
    return hashlib.sha256(scenario["id"].encode()).hexdigest()[:6]


def chosen(scenarios: list[dict], everything: bool = False) -> list[dict]:
    """Two situations per decision: one with an answer and, where there is one, one that needs a question. In a mixed order."""
    picked = []
    for decision in dict.fromkeys(s["decision"] for s in scenarios):
        own = [s for s in scenarios if s["decision"] == decision and not s.get("known_gap")]
        first = sorted(own, key=lambda s: ("asks" in s["expect"], key(s)))
        picked += own if everything else ([first[0], first[-1]] if len(first) > 1 else first)
    return sorted(picked, key=key)


def fact_line(fact: str) -> str:
    a = ask(fact)
    kind = f"number, {a['unit']}" if a["type"] == "number" and a.get("unit") else a["type"] if a["type"] != "choice" else "one of: " + ", ".join(map(str, a["values"]))
    return f"- `{fact}` ({kind}): {a['question']}"


def sheet(g, scenarios: list[dict]) -> str:
    out = ["# Assistant test", "", RULES, "## Decisions", ""]
    for d in advisable(g):
        out += [f"### {d.meta['id']} {d.stem}", "", *map(fact_line, logic_facts(linked_logic(g, d))), ""]
    return "\n".join(out + ["## Situations", "", *(f"- `{key(s)}`: {s['situation']}" for s in scenarios)]) + "\n"


def judge(g, s: dict, answer: dict | None) -> dict:
    """What the answer of the assistant leads to, compared with what the situation should lead to."""
    row = {"key": key(s), "id": s["id"], "situation": s["situation"], "contradicts": {}, "added": [], "got": None}
    if answer is None:
        return {**row, "result": "none"}
    try:
        same = find_object(g, str(answer.get("decision", "")).strip()).meta["id"] == s["decision"]
        if not same:
            return {**row, "result": "other-decision", "got": str(answer["decision"])}
        facts = answer.get("facts") or {}
        got = summary(advise(g, s["decision"], facts))
    except (SystemExit, TypeError, AttributeError, ValueError) as e:
        return {**row, "result": "invalid", "got": str(e)}
    told = {f: v for f, v in facts.items() if v not in (UNKNOWN, None)}
    vocabulary = facts_vocabulary()
    # a number that differs a little is no contradiction: the advice shows whether it matters
    row["contradicts"] = {f: v for f, v in told.items() if f in s["facts"] and vocabulary[f]["type"] != "number" and v != s["facts"][f]}
    row["added"] = sorted(set(told) - set(s["facts"]))
    want = s["expect"]
    if row["contradicts"]:
        result = "wrong"
    elif all(got[k] == v for k, v in want.items()) and got["asks"] == want.get("asks"):
        result = "right"
    elif want.get("asks") and facts.get(want["asks"]) == UNKNOWN:  # the text says that nobody knows: just as good as leaving it out
        result = "right"
    elif got["asks"]:
        result = "asks"
    else:
        result = "guessed" if want.get("asks") else "wrong"
    return {**row, "result": result, "got": text(got)}


def measure(g, scenarios: list[dict], answers: dict) -> dict:
    rows = [judge(g, s, answers.get(key(s))) for s in scenarios]
    n = Counter(r["result"] for r in rows)
    return {"situations": len(rows), "results": {k: n[k] for k in RESULTS}, "with_added_facts": sum(bool(r["added"]) for r in rows), "rows": rows}


def cmd_assistant_test(args) -> int:
    g, scenarios = dakb.load_docs(), dakb.load_yaml(FILE)["scenarios"]
    if not args.answers:
        paper = sheet(g, chosen(scenarios, args.all))
        if args.out:
            try:
                with open(args.out, "x", encoding="utf-8") as f:
                    f.write(paper)
            except OSError as e:
                sys.exit(f"cannot write {args.out}: {e}")
        else:
            print(paper, end="")
        return 0
    try:
        answers = json.loads(Path(args.answers).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"cannot read {args.answers}: {e}")
    if not isinstance(answers, dict) or not all(isinstance(a, dict) for a in answers.values()):
        sys.exit(f"{args.answers} must hold one object per situation")
    if strange := sorted(set(answers) - {key(s) for s in scenarios}):
        sys.exit(f"unknown situations in {args.answers}: {', '.join(strange)}")
    asked = chosen(scenarios, args.all)
    if set(answers) - {key(s) for s in asked}:
        sys.exit(f"{args.answers} answers more situations than the short sheet holds: add --all")
    m = measure(g, asked, answers)
    if args.json:
        print(json.dumps(m, indent=2, ensure_ascii=False))
        return 0
    for r in m["rows"]:
        if r["result"] != "right":
            print(f"{r['result'].upper()}  {r['key']} ({r['id']}): {r['situation']}\n  got: {r['got'] or 'nothing'}"
                  + (f"\n  contradicts the situation: {json.dumps(r['contradicts'])}" if r["contradicts"] else "")
                  + (f"\n  not in the expected facts: {', '.join(r['added'])}" if r["added"] else "") + "\n")
    for k, label in RESULTS.items():
        print(f"{k:<15}{m['results'][k]:>4} of {m['situations']}  {label}")
    print(f"\n{m['with_added_facts']} answers hold a fact that is not among the expected ones. Read the situation to see whether it was guessed.")
    return 0
