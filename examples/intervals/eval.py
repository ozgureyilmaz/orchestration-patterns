"""Rank proposed schedules against the fixed jobs.json fixture (Python 3.8+)."""

import argparse
import json
from pathlib import Path


def score(jobs, names):
    if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
        raise ValueError("expected a JSON array of job names")
    if len(set(names)) != len(names):
        raise ValueError("a job was scheduled twice")
    unknown = set(names).difference(jobs)
    if unknown:
        raise ValueError("unknown jobs: " + ", ".join(sorted(unknown)))

    ordered = sorted(names, key=lambda name: jobs[name]["start"])
    for left, right in zip(ordered, ordered[1:]):
        if jobs[left]["end"] > jobs[right]["start"]:
            raise ValueError(f"{left} overlaps {right}")
    return sum(jobs[name]["value"] for name in ordered)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidates", nargs="+", type=Path, help="candidate JSON files")
    paths = parser.parse_args().candidates
    jobs = json.loads(Path(__file__).with_name("jobs.json").read_text(encoding="utf-8"))
    winner = None
    best_value = -1
    for path in sorted(paths):
        try:
            names = json.loads(path.read_text(encoding="utf-8"))
            value = score(jobs, names)
        except (OSError, ValueError) as exc:
            print(f"{path}: rejected ({exc})")
            continue
        print(f"{path}: {value}")
        if value > best_value:
            winner, best_value = path, value

    if winner is None:
        print("no valid candidate")
        return 1
    print(f"winner: {winner} ({best_value})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
