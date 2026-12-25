"""Summarise 30-day check-in replies. Standard library only.

Usage: python summarise_replies.py replies.csv
"""
import csv
import json
import statistics
import sys
from collections import Counter

MIN_REPLIES_FOR_ROLES = 5  # below this, leave out the role breakdown
MIN_PER_ROLE = 3  # smaller roles are grouped, because they can identify someone
COLUMNS = {"learner_id", "role", "replied", "used", "use_case",
           "hours_saved_per_week", "blocker", "quote", "quote_ok"}


def clean(value):
    return (value or "").strip()


def percent(part, whole):
    return round(100 * part / whole) if whole else None


def summarise(rows):
    ids = [clean(r["learner_id"]) for r in rows]
    repeated = sorted(i for i, n in Counter(ids).items() if n > 1)
    if repeated:
        raise ValueError(f"Repeated learner_id: {', '.join(repeated)}")

    replies = [r for r in rows if clean(r["replied"]).lower() == "yes"]
    used, hours = Counter(), []
    for r in replies:
        answer = clean(r["used"]).lower()
        if answer not in ("yes", "partly", "no", ""):
            raise ValueError(f"{r['learner_id']}: used must be yes, partly, no or empty, not '{answer}'")
        used[answer or "not answered"] += 1
        if clean(r["hours_saved_per_week"]):
            value = float(clean(r["hours_saved_per_week"]))
            if not 0 <= value <= 60:
                raise ValueError(f"{r['learner_id']}: check hours_saved_per_week ({value})")
            hours.append(value)

    using = used["yes"] + used["partly"]
    result = {
        "invited": len(rows),
        "replied": len(replies),
        "response_rate_percent": percent(len(replies), len(rows)),
        "used": dict(used),
        "using_percent_of_replies": percent(using, len(replies)),
        "hours_saved_per_week": {
            "answered": len(hours),
            "median": statistics.median(hours) if hours else None,
            "min": min(hours, default=None),
            "max": max(hours, default=None),
        },
        "blockers": dict(Counter(clean(r["blocker"]).lower() for r in replies if clean(r["blocker"])).most_common()),
        "use_cases": [clean(r["use_case"]) for r in replies if clean(r["use_case"])],
        "quotes_allowed": [clean(r["quote"]) for r in replies
                           if clean(r["quote"]) and clean(r["quote_ok"]).lower() == "yes"],
        "note": "Self-reported. Covers only the people who replied.",
    }
    if len(replies) >= MIN_REPLIES_FOR_ROLES:
        roles = Counter(clean(r["role"]) or "unknown" for r in replies)
        grouped = Counter()
        for role, count in roles.items():
            grouped[role if count >= MIN_PER_ROLE else "other roles"] += count
        result["replies_by_role"] = dict(grouped.most_common())
    return result


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")
        rows = list(reader)
    print(json.dumps(summarise(rows), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        main(sys.argv[1])
    except (ValueError, OSError) as error:
        sys.exit(f"Error: {error}")
