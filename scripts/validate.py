#!/usr/bin/env python3
"""Small scaffold verification for statcan-updates specs and fixtures."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(path: str):
    with (ROOT / path).open() as f:
        return json.load(f)


def score_release(release: dict, rules: dict) -> tuple[int, list[str]]:
    text = "\n".join(str(release.get(field, "")) for field in rules["match_fields"])
    score = 0
    topics: list[str] = []
    for rule in rules["rules"]:
        if any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in rule["patterns"]):
            score += int(rule["score"])
            topics.append(rule["topic"])
    if any(re.search(pattern, text, flags=re.IGNORECASE) for pattern in rules.get("exclude_patterns", [])):
        score = 0
        topics = []
    return score, topics


def main() -> None:
    rules = load("rules/statcan-the-daily-matching-rules.json")
    assert rules["minimum_score"] >= 1
    assert len(rules["rules"]) >= 6
    load("config.schema.json")
    load("contracts/list-house-publishing-contract.json")
    load("contracts/homies-notification-contract.json")

    for fixture_path in sorted((ROOT / "fixtures").glob("*.json")):
        fixture = json.loads(fixture_path.read_text())
        score, topics = score_release(fixture, rules)
        matched = score >= rules["minimum_score"]
        assert matched == fixture["expected_match"], f"{fixture_path.name}: expected {fixture['expected_match']} got {matched}"
        for expected_topic in fixture.get("expected_topics", []):
            assert any(expected_topic in topic for topic in topics), f"{fixture_path.name}: missing topic {expected_topic}; got {topics}"

    print("statcan-updates scaffold validation passed")


if __name__ == "__main__":
    main()
