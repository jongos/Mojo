"""Reconstruct anonymous labels and tally the retained judgments."""
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / (name + ".json")).read_text(encoding="utf8"))


def indexed(name, ids):
    rows = read(name)
    result = {row["id"]: row for row in rows}
    if len(rows) != len(result) or set(result) != ids:
        raise ValueError(f"Missing, duplicate or unexpected cases in {name}")
    return result


def main():
    cases = read("cases")
    ids = {case["id"] for case in cases}
    if len(cases) != 12 or len(ids) != 12 or set(read("rubric")) != ids:
        raise ValueError("Invalid case coverage")
    names = ["previous", "short", "revised"]
    for name in names:
        if any(not row["output"].strip() for row in indexed(name, ids).values()):
            raise ValueError(f"Empty answer in {name}")
    judgments = indexed("judgments", ids)
    rng = random.Random(461)
    metrics = ["critical", "complete", "unnecessary"]
    counts = {name: dict.fromkeys(metrics, 0) for name in names}
    for case in cases:
        assessments = judgments[case["id"]]["assessments"]
        if set(assessments) != set("ABC"):
            raise ValueError("Incomplete assessments")
        for label, name in zip("ABC", rng.sample(names, 3)):
            for metric in metrics:
                value = assessments[label][metric]
                if type(value) is not bool:
                    raise ValueError(f"Invalid {metric}")
                counts[name][metric] += value
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    main()
