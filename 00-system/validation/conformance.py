"""Check a described architecture against the architecture rules with `scope: architecture`.

    dakb.py conformance my-architecture.yaml [--since main] [--fail-on any|new|none] [--json | --annotate]

The file stays where it is: it is read on this computer, and nothing is stored or sent. Never add the
architecture of a real organisation to this repository. The file describes three things:

    systems:    {Shop: {may_hold_personal_data: true}}
    data:       {Customer: {personal: true, owner: Head of Sales, source: Shop}}
    flows:      [{from: Shop, to: Reporting, data: [Customer]}]
    exceptions: [{rule: DA-ARL-0006, data: Customer, system: Reporting, reason: "...", decided_by: "...", until: 2027-06-30}]

Three optional answers keep the list of findings short:

    owner: Project lead                    # top of the file: the owner of all data that names no owner of its own
    Vacancy: {source: [Portal A, Portal B], separate_sources: true}   # each source holds its own part, never the same record
    Article: {source: Website, supplied_by: [Editor]}                 # the editor only supplies the source

A rule makes one of three assertions about every set of data, or only about those that meet `when`:

    assert: {field: owner, min: 1, max: 1}               # how many values a field has
    assert: {field: source, max: 1, max_unless: separate_sources}     # no maximum when that field of the data is true
    assert: {traceable_to: source, except: supplied_by}  # each system with a copy got it, directly or not, from the source
    assert: {held_in: {may_hold_personal_data: true}}    # each system with a copy has this value

What the file does not say is reported as unknown, and not as right or wrong. A system that sends data to the source
without getting it from there is such a question too: it may only supply the source, or be a second truth.
`--since` compares with the file in an earlier git revision: which findings are new, already there or no longer found. Both
versions meet the same rules on the same day. When they cannot be compared, every finding counts as new.
`--annotate` is for GitHub Actions (.github/actions/check-architecture): findings as messages on a pull request, and
the full answer in the summary of the job.
Exit code: 0 checked, 1 violations with severity error (`--fail-on new`: only new ones; `none`: never), 2 the file
cannot be read as an architecture. So with `--fail-on none` every code but 0 means that nothing was checked.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

import dakb
import reviews
from advisor import APPROVED

TOP = {"name", "owner", "systems", "data", "flows", "exceptions"}
FIELDS = {"systems": {"may_hold_personal_data": bool, "note": str}, "data": {"personal": bool, "owner": (str, list), "source": (str, list), "separate_sources": bool, "supplied_by": (str, list), "note": str}}
FLOW, EXCEPTION = {"from", "to", "data"}, {"rule", "data", "system", "reason", "decided_by", "until"}


def values(x) -> list:
    return [] if x in (None, "") else list(x) if isinstance(x, list) else [x]


def rules(g) -> list:
    return sorted((d for d in g.docs if d.is_object and d.otype == "architecture-rule" and (d.meta.get("rule") or {}).get("scope") == "architecture"),
                  key=lambda d: d.meta["id"])


def rule_problem(rule: dict) -> str | None:
    """What is wrong with the rule itself."""
    a, when = rule.get("assert") or {}, rule.get("when") or {}
    known = FIELDS["data"]
    if rule.get("for_type") != "data" or rule.get("severity") not in ("warning", "error"):
        return "a rule with `scope: architecture` needs `for_type: data` and a severity (warning, error)"
    if not isinstance(when, dict) or any(known.get(k) is not bool or not isinstance(v, bool) for k, v in when.items()):
        return f"`when` compares a yes/no field of data ({', '.join(k for k, t in known.items() if t is bool)}) with true or false"
    if set(a) <= {"field", "min", "max", "max_unless"} and known.get(a.get("max_unless"), bool) is bool and a.get("max_unless", "personal") in known and a.get("field") in known and {"min", "max"} & set(a) and all(type(a[k]) is int for k in ("min", "max") if k in a):
        return None
    if a.get("traceable_to") == "source" and set(a) <= {"traceable_to", "except"} and a.get("except", "supplied_by") == "supplied_by":
        return None
    if set(a) == {"held_in"} and isinstance(a["held_in"], dict) and a["held_in"] and all(k in FIELDS["systems"] and isinstance(v, bool) for k, v in a["held_in"].items()):
        return None
    return "`assert` must be {field, min and/or max, max_unless}, {traceable_to: source, except: supplied_by} or {held_in: {field of a system: true/false}}"


def problems(a, rule_ids: set[str]) -> list[str]:
    """Why a file is not a usable description. Unknown words are refused, so that a typing mistake cannot hide a finding."""
    if not isinstance(a, dict):
        return ["the file must be a list of names with values, starting with `systems:` and `data:`"]
    out = [f"unknown part `{k}`; known are {', '.join(sorted(TOP))}" for k in a if k not in TOP]
    if a.get("owner") is not None and not isinstance(a["owner"], str):
        out.append("`owner` at the top must be one text: the owner of all data that names no owner of its own")
    for part in ("systems", "data"):
        if not isinstance(a.get(part), dict) or not a[part]:
            out.append(f"`{part}` must list at least one name")
            continue
        for name, spec in a[part].items():
            if not isinstance(name, str) or not isinstance(spec if spec is not None else {}, dict):
                out.append(f"{part}: `{name}` must be a text, followed by its fields")
                continue
            for k, v in (spec or {}).items():
                if k not in FIELDS[part]:
                    out.append(f"{part}: `{name}` has an unknown field `{k}`; known are {', '.join(FIELDS[part])}")
                elif v is not None and (not isinstance(v, FIELDS[part][k]) or isinstance(v, list) and not all(isinstance(x, str) for x in v)):
                    out.append(f"{part}: `{name}`: `{k}` must be {'true or false' if FIELDS[part][k] is bool else 'a text or a list of texts'}")
    for part in ("flows", "exceptions"):
        if not isinstance(a.get(part) or [], list) or not all(isinstance(x, dict) for x in a.get(part) or []):
            out.append(f"`{part}` must be a list")
    if out:
        return out
    systems, data = a["systems"], a["data"]
    for name, spec in data.items():
        out += [f"data: `{name}` has {'source' if k == 'source' else '`supplied_by`'} `{s}`, which is not under systems" for k in ("source", "supplied_by") for s in values((spec or {}).get(k)) if s not in systems]
    for i, f in enumerate(a.get("flows") or [], 1):
        if set(f) != FLOW or not all(isinstance(x, str) for x in [f["from"], f["to"], *values(f["data"])]) or not values(f["data"]):
            out.append(f"flow {i} needs exactly from, to and data")
            continue
        out += [f"flow {i}: `{s}` is not under systems" for s in (f["from"], f["to"]) if s not in systems]
        out += [f"flow {i}: `{d}` is not under data" for d in values(f["data"]) if d not in data]
    for i, x in enumerate(a.get("exceptions") or [], 1):
        missing = [k for k in ("rule", "data", "reason", "decided_by", "until") if not x.get(k)]
        if not all(isinstance(x.get(k) or "", str) for k in ("rule", "data", "system", "reason", "decided_by")):
            out.append(f"exception {i}: rule, data, system, reason and decided_by must each be one text")
            continue
        if missing or set(x) - EXCEPTION:
            out.append(f"exception {i}: " + (f"needs {', '.join(missing)}" if missing else f"unknown field {', '.join(sorted(set(x) - EXCEPTION))}"))
            continue
        if type(x["until"]) is not dt.date:
            out.append(f"exception {i}: `until` must be a date, such as 2027-06-30")
        if x["rule"] not in rule_ids:
            out.append(f"exception {i}: there is no rule `{x['rule']}`; known are {', '.join(sorted(rule_ids))}")
        if x["data"] not in data or x.get("system") not in (None, *systems):
            out.append(f"exception {i}: its data or system is not in this file")
    return out


def holders(a: dict, name: str) -> list[str]:
    """The systems with a copy of this data, the source included."""
    found = values((a["data"][name] or {}).get("source")) + [s for f in a.get("flows") or [] if name in values(f["data"]) for s in (f["from"], f["to"])]
    return list(dict.fromkeys(found))


def reached(a: dict, name: str, start: str = "from", end: str = "to") -> set[str]:
    """The systems that this data reaches from its source, also through other systems. With `start` and `end` the other
    way round: the systems from which it reaches the source."""
    todo, seen = values((a["data"][name] or {}).get("source")), set()
    while todo:
        s = todo.pop()
        if s not in seen:
            seen.add(s)
            todo += [f[end] for f in a.get("flows") or [] if f[start] == s and name in values(f["data"])]
    return seen


def default_owner(a: dict) -> tuple[dict, list[str]]:
    """The description with the owner at its top filled in, and the data that it was filled in for. An empty list means
    that somebody wrote down that there is no owner, so that stays."""
    names = [n for n, spec in a["data"].items() if values(a.get("owner")) and (spec or {}).get("owner") is None]
    return {**a, "data": {n: {**(spec or {}), "owner": a["owner"]} if n in names else spec for n, spec in a["data"].items()}}, names


def judge(a: dict, rule: dict, name: str, told: bool = False) -> list[tuple[str, str | None, str, str]]:
    """(violation or unknown, system, text, place to repair it) for one rule and one set of data.

    In a file, an owner that is not written down is missing. In a conversation (`told`) the user may simply not have
    said it, so a field that was left out is unknown there; an empty list means that there is none.
    """
    spec, check = a["data"][name] or {}, rule["assert"]
    for k, v in (rule.get("when") or {}).items():
        if spec.get(k) is None:
            return [("unknown", None, f"the description does not say whether `{k}` is true or false", "data")]
        if spec[k] != v:
            return []
    if "field" in check:
        have, least, most = values(spec.get(check["field"])), check.get("min", 0), check.get("max")
        most = None if check.get("max_unless") and spec.get(check["max_unless"]) else most
        if told and spec.get(check["field"]) is None:
            return [("unknown", None, f"the description does not say what `{check['field']}` is, or that there is none", "data")]
        if len(have) >= least and (most is None or len(have) <= most):
            return []
        wanted = f"exactly {least}" if least == most else f"at least {least}" if most is None else f"{least} to {most}"
        hint = f", or `{check['max_unless']}: true` if each holds its own part" if check.get("max_unless") and len(have) > least else ""
        return [("violation", None, (f"`{check['field']}` has {len(have)} value{'s' * (len(have) > 1)} ({', '.join(have)})" if have else f"`{check['field']}` is empty") + f"; needed: {wanted}{hint}", "data")]
    if "traceable_to" in check:
        if not values(spec.get("source")):
            return [("unknown", None, "the description does not name a source, so copies cannot be traced", "data")]
        source, out = " or ".join(values(spec["source"])), []
        ok, supplies = reached(a, name), reached(a, name, "to", "from")
        for s in holders(a, name):
            if s in ok or s in supplies and s in values(spec.get(check.get("except"))):
                continue
            if s in supplies and check.get("except"):
                out.append(("unknown", s, f"{s} sends it to the source, {source}: does it only supply the source (then add it to `{check['except']}`), or is it corrected in {s} too?", "flow"))
            else:
                out.append(("violation", s, f"the copy in {s} does not come from the source, {source}", "flow"))
        return out
    out = []
    for s in holders(a, name):
        for k, v in check["held_in"].items():
            has = (a["systems"][s] or {}).get(k)
            if has is None:
                out.append(("unknown", s, f"the description does not say whether `{k}` is true for {s}", "system"))
            elif has != v:
                out.append(("violation", s, f"is in {s}, where `{k}` is {str(has).lower()}", "flow"))
    return out


def check(g, a: dict, today: dt.date, told: bool = False) -> dict:
    exceptions, used, findings = a.get("exceptions") or [], set(), []
    a, by_default = default_owner(a)
    for d in rules(g):
        for name in a["data"]:
            for state, system, text, place in judge(a, d.meta["rule"], name, told):
                f = {"rule": d.meta["id"], "title": d.meta["title"], "severity": d.meta["rule"]["severity"], "data": name, "system": system, "state": state, "finding": text, "place": place}
                for i, x in enumerate(exceptions):
                    if state == "violation" and x["rule"] == f["rule"] and x["data"] == name and x.get("system") in (None, system):
                        used.add(i)
                        f["exception"] = {"reason": x["reason"], "decided_by": x["decided_by"], "until": x["until"].isoformat()}
                        if x["until"] >= today:
                            f["state"] = "excepted"
                            break
                findings.append(f)
    return {"architecture": a.get("name"), "graph_version": dakb.graph_version(g), "rules": [d.meta["id"] for d in rules(g)], "findings": findings,
            **({"owner_of_the_rest": {"owner": a["owner"], "data": by_default}} if by_default else {}), "unused_exceptions": [i + 1 for i in range(len(exceptions)) if i not in used]}


def add_lines(text: str, a: dict, findings: list[dict]) -> None:
    """Give each finding the line where somebody can repair it: the flow that brings the data to a system, the system
    whose field is missing, or else the set of data."""
    def entries(node) -> dict:
        return {k.value: v for k, v in keys(node)}

    def keys(node) -> list:
        return [(k, v) for k, v in node.value if isinstance(k, yaml.ScalarNode)] if isinstance(node, yaml.MappingNode) else []
    top = entries(yaml.compose(text, Loader=yaml.SafeLoader))
    named = {part: {k.value: k.start_mark.line + 1 for k, _ in keys(top.get(part))} for part in ("systems", "data")}
    flows = top["flows"].value if isinstance(top.get("flows"), yaml.SequenceNode) else []
    for f in findings:
        name, system = f["data"], f["system"]
        f["line"] = named["data"].get(name)
        if f["place"] == "system":
            f["line"] = named["systems"].get(system)
        elif f["place"] == "flow":
            carries = [(x, n.start_mark.line + 1) for x, n in zip(a.get("flows") or [], flows) if name in values(x["data"])]
            f["line"] = next((line for end in ("to", "from") for x, line in carries if x[end] == system and system not in values((a["data"][name] or {}).get("source"))), f["line"])


def earlier(g, file: str, since: str, today: dt.date) -> tuple[list[dict] | None, str]:
    """The findings in an earlier version of the file, or why there are none to compare with."""
    path = Path(file).absolute()

    def git(*args: str) -> bytes | None:
        try:
            r = subprocess.run(["git", "-C", str(path.parent), *args], capture_output=True, timeout=60)
        except (OSError, subprocess.TimeoutExpired):
            return None
        return r.stdout if r.returncode == 0 else None
    if not since:
        return None, "this run has no earlier version"
    commit = git("rev-parse", "--verify", "--quiet", "--end-of-options", since + "^{commit}")
    if commit is None:
        return None, "the earlier version is not in this copy of the repository"
    text = git("show", f"{commit.decode().strip()}:./{path.name}")
    if text is None:
        return None, "the description did not exist in the earlier version"
    try:
        a = yaml.safe_load(text.decode("utf-8"))
    except (UnicodeDecodeError, yaml.YAMLError):
        a = None
    if problems(a, {d.meta["id"] for d in rules(g)}):
        return None, "the earlier version is not a usable description"
    return check(g, a, today)["findings"], ""


def compare(res: dict, before: list[dict] | None, why_not: str, since: str) -> None:
    """Mark what is new. A finding that changed counts as new: another text is another problem."""
    def key(f: dict) -> tuple:
        return f["rule"], f["data"], f["system"], f["state"], f["finding"]
    old, now = {key(f) for f in before or []}, {key(f) for f in res["findings"]}
    for f in res["findings"]:
        f["new"] = key(f) not in old
    res["compared"] = {"since": since[:7] if re.fullmatch("[0-9a-f]{40}", since) else since, "why_not": why_not, "gone": [f for f in before or [] if key(f) not in now]}


def merge(res: dict) -> None:
    """Ask a question once, for all the sets of data that it is about. Do this last: what is new is decided for each set."""
    def once(findings: list[dict]) -> list[dict]:
        out, asked = [], {}
        for f in findings:
            f = {k: v for k, v in f.items() if k != "place"}
            key = (f["rule"], f["system"], f["finding"], f.get("new"))
            if f["state"] == "unknown" and f["system"] and key in asked:
                asked[key]["data"] += f", {f['data']}"
                continue
            asked[key] = f
            out.append(f)
        return out
    res["findings"] = once(res["findings"])
    if "compared" in res:
        res["compared"]["gone"] = once(res["compared"]["gone"])


def owner_of_the_rest(res: dict) -> str | None:
    x = res.get("owner_of_the_rest")
    return f"{x['owner']}, the owner at the top of the description, counts as the owner of: {', '.join(x['data'])}." if x else None


def compared(res: dict) -> str | None:
    """One sentence on the comparison, or None when nobody asked for one."""
    if "compared" not in res:
        return None
    if res["compared"]["why_not"]:
        return f"Not compared, because {res['compared']['why_not']}. Every finding counts as new."
    new = sum(f["new"] for f in res["findings"])
    return f"Compared with {res['compared']['since']}: {new} new, {len(res['findings']) - new} already there, {len(res['compared']['gone'])} no longer found."


def render(res: dict) -> str:
    count = {s: sum(f["state"] == s for f in res["findings"]) for s in ("violation", "excepted", "unknown")}
    if "compared" in res and not res["compared"]["why_not"]:
        out = []
        for title, part in (("NEW", [f for f in res["findings"] if f["new"]]), ("ALREADY THERE", [f for f in res["findings"] if not f["new"]]),
                            ("NO LONGER FOUND", res["compared"]["gone"])):
            out += [f"{title}: {len(part)}", *listed(res, part), ""]
    else:
        out = listed(res, res["findings"])
    out += [f"Exception {i} matches no finding, and can be removed." for i in res["unused_exceptions"]]
    out += [s for s in [owner_of_the_rest(res), compared(res)] if s]
    return "\n".join(out + [f"{len(res['rules'])} rules checked: {count['violation']} violations, {count['excepted']} accepted exceptions, {count['unknown']} unknown"])


def listed(res: dict, findings: list[dict]) -> list[str]:
    out = []
    for rid in res["rules"]:
        mine = [f for f in findings if f["rule"] == rid]
        if not mine:
            continue
        out.append(f"{rid} {mine[0]['title']}")
        for f in mine:
            label = f["severity"].upper() if f["state"] == "violation" else f["state"].upper()
            x = f.get("exception")
            note = "" if not x else f". Exception until {x['until']}, decided by {x['decided_by']}: {x['reason']}" if f["state"] == "excepted" else f". The exception ended on {x['until']}"
            out.append(f"  {label}: {f['data']}: {f['finding']}{note}" + (f" (line {f['line']})" if f.get("line") else ""))
    return out


def tell_the_user(g, res: dict) -> list[str]:
    """What a person must hear with the findings: how many there are, what was not checked, and how far the rules can be trusted."""
    count = {s: sum(f["state"] == s for f in res["findings"]) for s in ("violation", "excepted", "unknown")}
    checked = [d for d in rules(g) if d.meta["id"] in res["rules"]]
    out = [s for s in [compared(res)] if s]
    out += [f"Findings that break a rule: {count['violation']}. Accepted exceptions: {count['excepted']}. Not possible to judge, because the description does not say enough: {count['unknown']}.",
           f"Only these points were checked: {'; '.join(d.stem for d in checked)}. This says nothing about the rest of the architecture, or about systems and flows that were not mentioned."]
    out += [s for s in [owner_of_the_rest(res)] if s]
    drafts = [d.stem for d in checked if not reviews.is_reviewed(d)]
    if drafts:
        out.append("No person has reviewed " + ("these rules" if len(drafts) == len(checked) else f"these rules: {'; '.join(drafts)}") + " yet: they are drafts.")
    elif any(d.meta["status"] not in APPROVED for d in checked):
        out.append("A person has reviewed these rules, but nobody has approved all of them.")
    return out


MAX_MESSAGES, MAX_SUMMARY = 10, 500_000  # GitHub shows 10 messages of each kind per step, and refuses a summary above 1 MiB


def message(kind: str, file: str, title: str, text: str, line: int | None = None) -> str:
    """One workflow command. The text comes from a file that anybody may have changed, so it must never start a command itself."""
    def safe(s: str, more: dict) -> str:
        for a, b in {"%": "%25", "\r": "%0D", "\n": "%0A", **more}.items():
            s = s.replace(a, b)
        return s
    in_property = {":": "%3A", ",": "%2C"}
    return f"::{kind} file={safe(file, in_property)}{f',line={line}' if line else ''},title={safe(title, in_property)}::{safe(text, {})}"


def stops(f: dict, fail_on: str) -> bool:
    return f["state"] == "violation" and f["severity"] == "error" and (fail_on == "any" or fail_on == "new" and f.get("new", True))


def annotations(res: dict, file: str, fail_on: str) -> list[str]:
    """New findings, and older ones only when they stop the job: nobody should have to search for the reason."""
    out: dict[str, list[str]] = {"error": [], "warning": [], "notice": []}
    for f in sorted(res["findings"], key=lambda f: not f.get("new", True)):
        if f["state"] == "excepted" or not (f.get("new", True) or stops(f, fail_on)):
            continue
        kind = "notice" if f["state"] == "unknown" else "error" if stops(f, fail_on) else "warning"
        older = "" if f.get("new", True) else "Already there before this change. "
        ended = f". The exception ended on {f['exception']['until']}" if f.get("exception") else ""
        out[kind].append(message(kind, file, f"{f['rule']} {f['title']}", f"{older}{f['data']}: {f['finding']}{ended}", f.get("line")))
    return [m for messages in out.values() for m in messages[:MAX_MESSAGES]]


def summary(g, res: dict) -> str:
    text = render(res)
    text = text if len(text) <= MAX_SUMMARY else text[:MAX_SUMMARY] + "\n... and more; run the check on your own computer for the rest"
    points = "\n".join(f"- {html.escape(s)}" for s in tell_the_user(g, res))
    return f"## Architecture check\n\n{points}\n\n<pre>{html.escape(text)}</pre>\n\nThe rules come from the [Architecture Knowledge Graph](https://archknowledge.github.io), version `{res['graph_version']}`.\n"


def cmd_conformance(args) -> int:
    def refuse(text: str) -> int:
        print(message("error", args.file, "Architecture check", text) if args.annotate else text, file=sys.stdout if args.annotate else sys.stderr)
        return 2
    g = dakb.load_docs()
    try:
        text = Path(args.file).read_text(encoding="utf-8")
        a = yaml.safe_load(text)
    except (OSError, UnicodeDecodeError, yaml.YAMLError) as e:
        return refuse(f"cannot read {args.file}: {' '.join(str(e).split())}")
    wrong = problems(a, {d.meta["id"] for d in rules(g)})
    if wrong:
        return refuse("\n".join([f"{args.file} is not a usable description:"] + [f"  - {w}" for w in wrong]))
    today = dt.date.today()
    res = check(g, a, today)
    add_lines(text, a, res["findings"])
    if args.since is not None:
        compare(res, *earlier(g, args.file, args.since, today), args.since)
    merge(res)
    if args.annotate:
        print("\n".join([*annotations(res, args.file, args.fail_on), *[s for s in [compared(res)] if s], f"{len(res['findings'])} findings; see the summary of this job for all of them"]))
        if os.environ.get("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
                f.write(summary(g, res))
    else:
        print(json.dumps(res, indent=2, ensure_ascii=False) if args.json else render(res))
    return 1 if any(stops(f, args.fail_on) for f in res["findings"]) else 0
