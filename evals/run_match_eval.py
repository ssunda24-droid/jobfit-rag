"""Measure match-classification accuracy on labeled cases (calls the live Groq API).

Run from the project root: python -m evals.run_match_eval [--runs 3] [--cases PATH]
"""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

from src.analysis.match_analyzer import analyze_matches
from src.ingestion.chunker import split_text

STATUSES = ["SUPPORTED", "PARTIAL", "MISSING"]
CASES_PATH = Path(__file__).with_name("match_cases.json")


def bullet_problems(match, resume):
    """Return bullet text that may be invented. A heuristic: review each flag by hand."""
    problems = []
    resume_numbers = set(re.findall(r"\d+(?:\.\d+)?", resume))
    resume_words = set(re.findall(r"[a-z0-9+#]+", resume.lower()))
    for field in ("concise_bullet", "detailed_bullet"):
        bullet = match[field]
        if match["status"] == "MISSING":
            if bullet.strip():
                problems.append(f"{field} should be empty for MISSING")
            continue
        if not bullet.strip():
            problems.append(f"{field} is empty")
        for number in re.findall(r"\d+(?:\.\d+)?", bullet):
            if number not in resume_numbers:
                problems.append(f"{field}: number '{number}' not in resume")
        # Capitalized words after the first one are usually tools or names.
        for word in re.findall(r"[A-Za-z0-9+#]+", bullet)[1:]:
            if word[0].isupper() and word.lower() not in resume_words:
                problems.append(f"{field}: name '{word}' not in resume")
    return problems


def run_once(groups):
    rows = []
    for group in groups:
        chunks = [document.page_content for document in split_text(group["resume"])]
        # One call per resume, like the app, so candidates' evidence never mixes.
        matches = analyze_matches([(case["requirement"], chunks) for case in group["cases"]])
        for case, match in zip(group["cases"], matches):
            rows.append((group, case, match))
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=1, help="repeat to see run-to-run variation")
    parser.add_argument("--cases", type=Path, default=CASES_PATH, help="labeled cases file")
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("--runs must be at least 1")

    groups = json.loads(args.cases.read_text())
    rows = []
    for run in range(1, args.runs + 1):
        run_rows = run_once(groups)
        rows.extend(run_rows)
        correct = sum(case["expected"] == match["status"] for _, case, match in run_rows)
        print(f"Run {run}: {correct}/{len(run_rows)} correct ({correct / len(run_rows):.0%})")

    confusion = Counter((case["expected"], match["status"]) for _, case, match in rows)
    print("\nExpected (rows) vs model (columns), all runs")
    print(" " * 10 + "".join(f"{status:>11}" for status in STATUSES))
    for expected in STATUSES:
        print(f"{expected:<10}" + "".join(f"{confusion[expected, got]:>11}" for got in STATUSES))

    too_generous = sum(
        count for (expected, got), count in confusion.items()
        if STATUSES.index(got) < STATUSES.index(expected)
    )
    correct = sum(confusion[status, status] for status in STATUSES)
    print(f"\nAccuracy: {correct}/{len(rows)} ({correct / len(rows):.0%})")
    print(f"Too generous: {too_generous}   Too strict: {len(rows) - correct - too_generous}")
    print(f"MISSING marked as SUPPORTED (worst mistake): {confusion['MISSING', 'SUPPORTED']}")

    print("\nDisagreements")
    wrong = Counter(
        (group["name"], case["requirement"], case["expected"], match["status"], case["why"])
        for group, case, match in rows if case["expected"] != match["status"]
    )
    for (name, requirement, expected, got, why), count in wrong.items():
        print(f"- [{name}] {requirement}: expected {expected}, got {got} in {count}/{args.runs} runs")
        print(f"    Label reason: {why}")
    if not wrong:
        print("- none")

    print("\nBullets to review (possible invented facts)")
    flagged = 0
    for group, case, match in rows:
        problems = bullet_problems(match, group["resume"])
        if problems:
            flagged += 1
            print(f"- [{group['name']}] {case['requirement']} ({match['status']}): {'; '.join(problems)}")
            print(f"    {match['concise_bullet']} | {match['detailed_bullet']}")
    print(f"{flagged}/{len(rows)} results flagged")


if __name__ == "__main__":
    main()
