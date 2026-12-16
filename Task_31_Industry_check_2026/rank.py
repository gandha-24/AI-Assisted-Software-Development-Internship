"""Count most frequent skills from skills.csv and print the top 10."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path


def rank_skills(csv_path: Path = Path("skills.csv"), top_n: int = 10) -> list[tuple[str, int]]:
    counts: Counter[str] = Counter()
    with csv_path.open("r", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            for skill in row["skills"].split(";"):
                clean = skill.strip()
                if clean:
                    counts[clean] += 1
    return counts.most_common(top_n)


def main() -> int:
    ranked = rank_skills()
    print("Top 10 Skills (from 5 verified India AI job postings):")
    for idx, (skill, count) in enumerate(ranked, start=1):
        print(f"{idx:2d}. {skill}: {count}/5")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
