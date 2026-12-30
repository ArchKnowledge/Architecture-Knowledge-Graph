"""What a change to shared data means for the systems that use it.

    datacontract breaking old.odcs.yaml new.odcs.yaml --no-inline-references --output-format json > changes.json
    dakb.py impact changes.json --architecture my-architecture.yaml --data Order [--system Shop] [--json]

An existing tool, the Data Contract CLI, compares the two versions of the contract. This command adds what that tool
does not say: which changes a person must judge, which systems get the data, and how to go on. The architecture is the
same file as for `dakb.py conformance`. Both files are read on this computer, and nothing is stored or sent.

A change that this command does not recognise goes to a person: it is never counted as safe.
Exit code: 0 nothing breaks, 1 something breaks, 2 the input cannot be used.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

import conformance
import dakb
from decision_engine import facts_vocabulary, find_object, ref_record

DECISION, FACT, MEANING = "DA-ADR-0025", "schema.users_unaffected", "schema.meaning_changes"  # the tool cannot see a change in meaning
LEVELS, CHANGES = {"info", "warning", "error"}, {"added", "removed", "updated"}
FALLBACK = "metadata-or-unknown-change"  # the rule of the tool for everything that it does not grade itself
# Parts of a contract that say nothing about the data itself.
ABOUT_THE_CONTRACT = {"version", "apiVersion", "tags", "team", "support", "contractCreatedTs"}


def problems(res) -> list[str]:
    """Why this is not a result of `datacontract breaking` that can be trusted to be complete."""
    if not isinstance(res, dict) or not isinstance(res.get("entries"), list):
        return ["this is not the JSON result of `datacontract breaking --output-format json`"]
    out = []
    if res.get("perspective") != "consumer":
        out.append("the comparison must be made for the users of the data: use `--perspective consumer`, which is the default")
    for i, e in enumerate(res["entries"], 1):
        if not isinstance(e, dict) or not isinstance(e.get("path"), str) or not e["path"] or not isinstance(e.get("rule_id"), str):
            out.append(f"change {i} has no path or rule")
        elif e.get("level") not in LEVELS or e.get("change_type") not in CHANGES:
            out.append(f"change {i} has an unknown level or type: {e.get('level')}, {e.get('change_type')}")
    if isinstance(res.get("is_breaking"), bool) and not out and res["is_breaking"] != any(e["level"] == "error" for e in res["entries"]):
        out.append("the result contradicts itself about whether something breaks")
    return out


def sort_changes(entries: list[dict]) -> dict[str, list[dict]]:
    """Each change once: it breaks something, a person must judge it, or it is safe."""
    graded = [e["path"] for e in entries if e["rule_id"] != FALLBACK]
    wrapper = {e["path"] for e in entries if e["rule_id"] == FALLBACK and any(p.startswith(e["path"] + ".") for p in graded)}  # its parts are graded
    whole = {e["path"] for e in entries if e["change_type"] in ("added", "removed")} - wrapper
    out: dict[str, list[dict]] = {"breaks": [], "judge": [], "safe": []}
    for e in entries:
        parts = e["path"].split(".")
        if e["level"] == "error":
            kind = "breaks"
        elif e["level"] == "warning" or parts[-1] == "classification":  # no program notices that data became personal
            kind = "judge"
        elif e["path"] in wrapper or any(".".join(parts[:i]) in whole for i in range(1, len(parts))):
            continue  # belongs to a change that is in the list itself
        elif e["rule_id"] == FALLBACK:
            if parts[0] in ABOUT_THE_CONTRACT or parts[-1] == "tags":
                continue
            kind = "judge"
        else:
            kind = "judge" if e.get("direction") == "undetermined" else "safe"
        out[kind].append({"what": short(e["path"]), "change": e["change_type"], "from": e.get("old_value"), "to": e.get("new_value")})
    return out


def short(path: str) -> str:
    """`schema.orders.properties.amount.description` as `orders.amount.description`."""
    parts = path.split(".")
    if parts[0] != "schema":
        return path
    return ".".join(p for i, p in enumerate(parts) if i and not (p == "properties" and i % 2 == 0))


def users(a: dict, name: str, system: str) -> list[dict]:
    """The systems that get this data from the system, nearest first, each with the way it gets there."""
    way, todo = {system: []}, [system]
    while todo:
        s = todo.pop(0)
        for f in a.get("flows") or []:
            if f["from"] == s and name in conformance.values(f["data"]) and f["to"] not in way:
                way[f["to"]] = way[s] + [s]
                todo.append(f["to"])
    return [{"system": s, "through": w[1:]} for s, w in way.items() if s != system]


def impact(g, changes: dict, a: dict, name: str, system: str) -> dict:
    sorted_, spec = sort_changes(changes["entries"]), a["data"][name] or {}
    question = facts_vocabulary()[MEANING if not sorted_["breaks"] else FACT]["question"]
    return {"data": name, "system": system, "owner": conformance.values(spec.get("owner")), **sorted_, "users": users(a, name, system),
            "decision": ref_record(g, find_object(g, DECISION).stem), "question": question, "graph_version": dakb.graph_version(g)}


def line(c: dict) -> str:
    if c["change"] == "updated":
        return f"{c['what']}: '{c['from']}' became '{c['to']}'"
    value = c["to"] if c["change"] == "added" else c["from"]
    return f"{c['what']}: {c['change']}" + (f" '{value}'" if value else "")


def render(res: dict) -> str:
    out = [f"{res['data']}, changed in {res['system']}"]
    if res["breaks"]:
        out += ["Breaks programs that use it:"] + [f"  {line(c)}" for c in res["breaks"]]
    if res["judge"]:
        out += ["A person must judge whether the meaning, or what is allowed with it, changes:"] + [f"  {line(c)}" for c in res["judge"]]
    if res["safe"]:
        out += ["Safe for programs that ignore what they do not know:"] + [f"  {line(c)}" for c in res["safe"]]
    if not res["breaks"] and not res["judge"]:
        out.append("Nothing in the structure breaks a user.")
    if not res["users"]:
        out.append(f"The description names no system that gets {res['data']} from {res['system']}. Check that before you rely on it.")
    else:
        out += [f"Systems that get {res['data']}:"] + [f"  {u['system']}" + (f", through {' and '.join(u['through'])}" if u["through"] else "") for u in res["users"]]
        if res["breaks"] or res["judge"]:
            out.append("Ask each of them which of these fields they use: the description does not say that.")
    if res["breaks"]:
        out += [f"How to go on: {res['decision']['title']}", f"  python 00-system/validation/dakb.py advise {DECISION} --fact {MEANING}=unknown --fact {FACT}=no"]
    elif res["judge"]:
        out += [f"Before you go on, ask the owner{' (' + ', '.join(res['owner']) + ')' if res['owner'] else ''}: {res['question']}",
                "  A changed meaning breaks its users, also when every program keeps running."]
    return "\n".join(out + [f"{len(res['breaks'])} breaking, {len(res['judge'])} to judge, {len(res['safe'])} safe; {len(res['users'])} systems get the data"])


def cmd_impact(args) -> int:
    def refuse(text: str) -> int:
        print(text, file=sys.stderr)
        return 2
    g = dakb.load_docs()
    try:
        changes = json.loads(sys.stdin.read() if args.changes == "-" else Path(args.changes).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return refuse(f"cannot read {args.changes}: {e}")
    try:
        a = dakb.load_yaml(Path(args.architecture))
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as e:
        return refuse(f"cannot read {args.architecture}: {' '.join(str(e).split())}")
    wrong = problems(changes) or conformance.problems(a, {d.meta["id"] for d in conformance.rules(g)})
    if wrong:
        return refuse("\n".join(["this input cannot be used:"] + [f"  - {w}" for w in wrong[:20]]))
    if args.data not in a["data"]:
        return refuse(f"`{args.data}` is not under data in {args.architecture}; known are {', '.join(a['data'])}")
    sources = conformance.values((a["data"][args.data] or {}).get("source"))
    system = args.system or (sources[0] if len(sources) == 1 else None)
    if system is None:
        return refuse(f"`{args.data}` has {len(sources)} sources in {args.architecture}: say with --system which system changes it")
    if system not in a["systems"]:
        return refuse(f"`{system}` is not under systems in {args.architecture}; known are {', '.join(a['systems'])}")
    res = impact(g, changes, a, args.data, system)
    print(json.dumps(res, indent=2, ensure_ascii=False) if args.json else render(res))
    return 1 if res["breaks"] else 0
