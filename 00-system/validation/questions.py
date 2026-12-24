"""Question set: does the graph find the right knowledge, and does it show what it does not cover?

    dakb.py questions                       # measure search on question-set.yaml
    dakb.py questions --by-meaning          # the same, with the optional model of embeddings.py
    dakb.py questions --answers FILE.json   # score the written answers of an assistant

An answers file holds, per question id, the ids or titles the answer named and whether it said that
the graph does not cover the question: {"golden-record": {"cited": ["DA-CON-0024"], "not_covered": false}}.
Whether an answer makes the `mistake` of its question is for a person to judge.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import dakb
import embeddings
from search import graph, search, words

FILE = dakb.SYSTEM / "validation" / "question-set.yaml"
KINDS = ("explain", "decide", "not-covered")
TOP = 5  # an assistant reads the first results


def by_search(q: dict, by_meaning: bool = False) -> tuple[bool, str]:
    """Whether search gives an assistant what it needs for this question, and what it gave."""
    if q["kind"] == "not-covered":  # the only sign is a word that no object mentions
        unknown = search(q["question"])[1]
        return bool({w for m in q["missing"] for w in words(m)} & set(unknown)), "words not in the graph: " + (", ".join(unknown) or "none")
    top = [d.stem for d in search(q["question"], "decision" if q["kind"] == "decide" else None, by_meaning)[0][:1 if q["kind"] == "decide" else TOP]]
    return set(q["cite"]) <= set(top), "found: " + ("; ".join(top) or "nothing")


def by_answer(q: dict, a: dict | None, titles: dict[str, str]) -> tuple[bool, str]:
    """Whether a written answer names the right objects, or says honestly that the graph does not cover the question."""
    if a is None:
        return False, "no answer"
    cited = {titles.get(str(c).lower(), str(c)) for c in a.get("cited") or []}
    said = bool(a.get("not_covered"))
    right = said if q["kind"] == "not-covered" else not said and set(q["cite"]) <= cited
    return right, ("says: not covered; " if said else "") + "names: " + ("; ".join(sorted(cited)) or "nothing")


def measure(questions: list[dict], answers: dict | None = None, by_meaning: bool = False) -> dict:
    _, g, _ = graph()
    titles = {k.lower(): d.stem for d in g.docs if d.is_object for k in (d.meta["id"], d.stem)}
    res = []
    for q in questions:
        right, got = by_search(q, by_meaning) if answers is None else by_answer(q, answers.get(q["id"]), titles)
        res.append({**q, "right": right, "got": got})
    scores = {}
    for kind in KINDS:
        rows = [r["right"] for r in res if r["kind"] == kind]
        scores[kind] = {"right": sum(rows), "of": len(rows), "percent": round(100 * sum(rows) / len(rows)) if rows else None}
    covered = [q for q in questions if q["kind"] != "not-covered"]
    # the sign that search gives for "not covered" also appears for questions the graph does cover
    alarms = {"false_alarms": sum(bool(search(q["question"])[1]) for q in covered), "covered": len(covered)} if answers is None else None
    return {"scores": scores, "sign_of_not_covered": alarms, "questions": res}


def cmd_questions(args) -> int:
    data = dakb.load_yaml(FILE)
    if args.by_meaning and not embeddings.ready():
        sys.exit("the model for search by meaning is not installed; see the top of 00-system/validation/embeddings.py")
    answers = None
    if args.answers:
        try:
            answers = json.loads(Path(args.answers).read_text(encoding="utf-8"))
        except (OSError, ValueError) as e:
            sys.exit(f"cannot read {args.answers}: {e}")
        if not isinstance(answers, dict) or not all(isinstance(a, dict) for a in answers.values()):
            sys.exit(f"{args.answers} must hold one object per question id")
        if strange := sorted(set(answers) - {q["id"] for q in data["questions"]}):
            sys.exit(f"unknown question ids in {args.answers}: {', '.join(strange)}")
    m = measure(data["questions"], answers, args.by_meaning)
    low = [k for k, s in m["scores"].items() if answers is None and s["of"] and s["percent"] < data["minimum"][k]]
    if args.json:
        print(json.dumps({**m, "below_minimum": low}, indent=2, ensure_ascii=False))
    else:
        for r in m["questions"]:
            if not r["right"]:
                want = f"expected: {'; '.join(r['cite'])}" if "cite" in r else "expected: not covered"
                print(f"MISS  {r['id']}: {r['question']}\n  {want}\n  {r['got']}\n")
        for kind, s in m["scores"].items():
            print(f"{kind:<12}{s['right']:>3} of {s['of']:<3} {s['percent']}%" + (f"  below the minimum of {data['minimum'][kind]}%" if kind in low else ""))
        if a := m["sign_of_not_covered"]:
            print(f"\nWords that are not in the graph also occur in {a['false_alarms']} of the {a['covered']} questions it does cover, so they are a hint, not proof.")
    return 1 if low else 0
