"""Decision scenarios: does the machine give the advice an architect would expect, and what does a change do to it?

    dakb.py scenarios                      # run decision-scenarios.yaml
    dakb.py scenarios --base origin/main   # also: which advice differs from the base

The comparison runs every combination of facts of every decision, on the base with its own engine, so
that a change in the engine shows up as well. The change report of a pull request includes it.
"""
from __future__ import annotations

import io
import itertools
import json
import os
import subprocess
import sys
import tarfile
import tempfile
from collections import Counter
from pathlib import Path

import dakb
from advisor import advisable, advise, linked_logic, logic_facts
from decision_engine import candidates, conditions_on, targets

FILE = dakb.SYSTEM / "validation" / "decision-scenarios.yaml"


def summary(a: dict) -> dict:
    """The part of an answer that a change can make different: options per outcome, warnings, the next question."""
    asks = next((m["fact"] for m in a["missing_facts"] if m["required"]), None)
    return {"options": [x["options"][0]["title"] for x in a["advice"] if x["options"]],
            "outcomes": [x["from"].get("outcome", x["from"]["title"]) for x in a["advice"]],
            "avoid": [o["title"] for x in a["advice"] for o in x["avoid"]], "asks": asks}


def text(s: dict) -> str:
    parts = [" + ".join(s["options"]) or "no option", "" if not s["avoid"] else f"avoid {', '.join(s['avoid'])}",
             "" if not s["asks"] else f"asks {s['asks']}"]
    return "; ".join(p for p in parts if p) + f" ({', '.join(s['outcomes']) or 'no outcome yet'})"


def from_examples(g) -> list[dict]:
    """The steps of the worked examples: their advice has to stay right as well."""
    return [{"id": f"{d.meta['id'].lower()}-{i}", "decision": targets([s["decision"]])[0], "situation": s["situation"], "facts": s["facts"],
             "expect": {"options": s["advice"]}} for d in g.docs if d.is_object for i, s in enumerate(d.meta.get("steps") or [], 1)]


def run(g, scenarios: list[dict]) -> list[dict]:
    """Per scenario: ok, gap (a known gap, still there), closed (a known gap that is gone) or failed."""
    res = []
    for s in scenarios:
        got, want = summary(advise(g, s["decision"], s["facts"])), s["expect"]
        right = all(got[k] == v for k, v in want.items()) and got["asks"] == want.get("asks")
        state = ("closed" if s.get("known_gap") else "ok") if right else "gap" if s.get("known_gap") else "failed"
        res.append({"id": s["id"], "decision": s["decision"], "situation": s["situation"], "expect": want, "got": got, "state": state,
                    "known_gap": s.get("known_gap")})
    return res


def situations(g) -> dict[str, dict]:
    """The advice for every combination of facts, per decision."""
    res = {}
    for d in advisable(g):
        logic = linked_logic(g, d)
        facts = logic_facts(logic)
        trees, rules = [t.meta["decision_logic"] for t in logic["decision-tree"]], [r.meta["rule"] for r in logic["recommendation-rule"]]
        values = [candidates(f, conditions_on(f, trees, rules)) for f in facts]
        res[d.stem] = {json.dumps(dict(sorted(zip(facts, v)))): summary(advise(g, d.stem, dict(zip(facts, v)))) for v in itertools.product(*values)}
    return res


def snapshot() -> dict:
    g = dakb.load_docs()
    return {"situations": situations(g), "scenarios": run(g, dakb.load_yaml(FILE)["scenarios"] + from_examples(g)) if FILE.exists() else []}


def snapshot_at(ref: str) -> dict:
    """The same for a Git reference, in a temporary copy, with the engine of that version if it has this module."""
    commit = subprocess.run(["git", "merge-base", ref, "HEAD"], cwd=dakb.ROOT, capture_output=True, text=True, check=True).stdout.strip()
    archive = subprocess.run(["git", "archive", commit], cwd=dakb.ROOT, capture_output=True, check=True).stdout
    with tempfile.TemporaryDirectory() as tmp:
        with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
            tar.extractall(tmp, filter="data")
        own = Path(tmp) / "00-system" / "validation" / "scenarios.py"
        engine = own if own.exists() else Path(__file__).resolve()
        r = subprocess.run([sys.executable, str(engine)], env={**os.environ, "DAKB_ROOT": tmp}, capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(f"cannot work out the advice of {ref}: {r.stderr.strip()[-300:]}")
        return json.loads(r.stdout)


def compare(ref: str) -> dict:
    old, new = snapshot_at(ref), snapshot()
    decisions = {}
    for name in sorted(set(old["situations"]) | set(new["situations"])):
        a, b = old["situations"].get(name, {}), new["situations"].get(name, {})
        both = [k for k in b if k in a]
        moves = Counter((text(a[k]), text(b[k])) for k in both if a[k] != b[k])
        decisions[name] = {"compared": len(both), "changed": sum(moves.values()), "only_before": len(a) - len(both), "only_now": len(b) - len(both),
                           "moves": [{"before": x, "now": y, "situations": n} for (x, y), n in moves.most_common()]}
    before = {s["id"]: s for s in old["scenarios"]}
    changed = [{"id": s["id"], "situation": s["situation"], "before": text(before[s["id"]]["got"]), "now": text(s["got"])}
               for s in new["scenarios"] if s["id"] in before and before[s["id"]]["got"] != s["got"]]
    return {"decisions": decisions, "scenarios": changed}


def render(c: dict, md: bool = False) -> str:
    """The comparison for the change report."""
    total = sum(d["compared"] for d in c["decisions"].values())
    out = ["## Advice\n" if md else "ADVICE"]
    touched = {n: d for n, d in c["decisions"].items() if d["changed"] or d["only_before"] or d["only_now"]}
    if not touched and not c["scenarios"]:
        return "\n".join(out + [f"No advice changed ({len(c['decisions'])} decisions, {total} situations compared)."]) + "\n"
    for name, d in touched.items():
        out.append(f"{'**' if md else ''}{name}{'**' if md else ''}: the advice changed in {d['changed']} of {d['compared']} situations"
                   + (f"; the facts changed, so {d['only_now']} situations are new and {d['only_before']} are gone" if d["only_now"] or d["only_before"] else "")
                   + ("\n" if md else ""))
        out += [f"- {m['situations']}×: {m['before']} → {m['now']}" for m in d["moves"]] + [""]
    if c["scenarios"]:
        out.append("Scenarios with other advice:" + ("\n" if md else ""))
        out += [f"- {s['id']}: {s['before']} → {s['now']}. {s['situation']}" for s in c["scenarios"]]
    return "\n".join(out).rstrip() + "\n"


def cmd_scenarios(args) -> int:
    g = dakb.load_docs()
    res = run(g, dakb.load_yaml(FILE)["scenarios"] + from_examples(g))
    comparison = compare(args.base) if args.base else None
    if args.json:
        print(json.dumps({"scenarios": res, "comparison": comparison}, indent=2, ensure_ascii=False))
    else:
        for s in res:
            if s["state"] != "ok":
                print(f"{s['state'].upper()}  {s['id']}: {s['situation']}\n  expected: {json.dumps(s['expect'], ensure_ascii=False)}\n  got:      {text(s['got'])}")
                print("  " + ("The advice is right now: remove `known_gap`." if s["state"] == "closed" else f"known gap: {s['known_gap']}" if s["known_gap"] else "") + "\n")
        n = Counter(s["state"] for s in res)
        if comparison:
            print(render(comparison))
        print(f"{len(res)} scenarios: {n['ok']} as expected, {n['gap']} known gaps, {n['failed']} failed, {n['closed']} gaps closed")
    return 1 if any(s["state"] in ("failed", "closed") for s in res) else 0


if __name__ == "__main__":  # used by snapshot_at
    print(json.dumps(snapshot()))
