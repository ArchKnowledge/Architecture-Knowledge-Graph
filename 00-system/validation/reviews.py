"""Which objects a person has reviewed, and when to look again.

A review is an evidence item of type `review`. It counts once the owner has accepted it, by merging the pull
request that adds it:

    evidence:
      - {type: review, by: github-name, date: 2027-01-20, version: 0.1.0, ref: "https://github.com/.../issues/110"}

`date` is the day on which the owner accepted the review, `version` the version that the reviewer read. The next
review follows from the date, so it is not stored. A new MINOR or MAJOR version needs a new look; a PATCH only
changes wording (release-process.md). A review approves nothing (AR-001).
"""
from __future__ import annotations

import datetime as dt

import dakb

SPEC = dakb.load_yaml(dakb.SYSTEM / "metadata" / "metadata-schema.yaml")["fields"]["evidence"]["item"]
AGAIN_AFTER_YEARS = SPEC["review_again_after_years"]


def content(version) -> tuple[int, ...]:
    """MAJOR.MINOR as numbers: the part of a version that changes with the content."""
    return tuple(int(x) for x in str(version).split(".")[:2])


def reviews(d) -> list[dict]:
    """The usable reviews of an object, the oldest first."""
    found = [e for e in d.meta.get("evidence") or [] if isinstance(e, dict) and e.get("type") == "review" and e.get("version") and dakb.as_date(e.get("date"))]
    return sorted(found, key=lambda e: dakb.as_date(e["date"]))


def last_review(d) -> dict | None:
    return reviews(d)[-1] if reviews(d) else None


def is_reviewed(d) -> bool:
    """A person has reviewed the content as it is now."""
    last = last_review(d)
    return bool(last) and content(last["version"]) == content(d.meta["version"])


def next_review(d) -> dt.date | None:
    """Two years after the last review was accepted; none before the first review."""
    if not (last := last_review(d)):
        return None
    day = dakb.as_date(last["date"])
    try:
        return day.replace(year=day.year + AGAIN_AFTER_YEARS)
    except ValueError:  # 29 February
        return day.replace(year=day.year + AGAIN_AFTER_YEARS, day=28)


def state(d, today: dt.date) -> str:
    """first: never reviewed; changed: other content since the review; due: time to look again; done."""
    if not last_review(d):
        return "first"
    return "changed" if not is_reviewed(d) else "due" if next_review(d) <= today else "done"


def state_together(parts: list, today: dt.date) -> str:
    """One state for objects that are reviewed together, such as a decision and its tree: what is most needed."""
    found = {state(d, today) for d in parts}
    return next((s for s in ("first", "changed", "due") if s in found), "done")


def check(v, objs: list) -> None:
    """A review names a person whom the owner listed as reviewer, the day and the version (E108)."""
    from governance_engine import norm, role_members
    listed = role_members(v.cfg, "reviewer")
    for d in objs:
        for e in d.meta.get("evidence") or []:
            if not isinstance(e, dict) or e.get("type") != "review":
                continue
            day, version = dakb.as_date(e.get("date")), str(e.get("version") or "")
            if not day or day > v.today:
                v.err("E108-review-record", d, f"review {e.get('ref')!r} needs the date on which it was accepted, not in the future")
            if not dakb.SEMVER.match(version) or (dakb.SEMVER.match(str(d.meta.get("version"))) and content(version) > content(d.meta["version"])):
                v.err("E108-review-record", d, f"review {e.get('ref')!r} needs the version that was reviewed")
            if norm(e.get("by")) not in listed:
                v.err("E108-review-record", d, f"'{e.get('by')}' is not a member of the role 'reviewer' in roles.yaml")
