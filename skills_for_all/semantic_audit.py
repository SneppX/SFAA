"""Deterministic lexical similarity audit for catalog triage.

Similarity scores identify candidates for human review; they do not establish
that two skills or agents are duplicates.
"""
from __future__ import annotations

import argparse
import heapq
import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Any

from skills_for_all.validator import _markdown_files, _validate_entry

STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "has",
    "have", "how", "in", "into", "is", "it", "of", "on", "or", "our", "that",
    "the", "their", "this", "to", "with", "will", "your", "you", "we",
    "design", "analysis", "engineering", "review", "system", "workflow",
    "validation", "evidence", "domain", "specific", "safe", "safety", "task",
    "work", "build", "create", "deliver", "use", "using", "ensure", "define",
    "measure", "test", "tests", "include", "including", "result", "results",
    "plan", "guide", "guidance", "specialist", "agent", "implementation",
    "recommendation", "recommendations", "risk", "risks", "output", "criteria",
    "explicit", "reproducible", "bounded", "document", "documented",
}


def _features(entry: dict[str, Any], kind: str) -> Counter[str]:
    body = entry["body"]
    headings = " ".join(
        line.lstrip("#").strip()
        for line in body.splitlines()
        if line.lstrip().startswith("#")
    )
    if kind == "agent":
        responsibilities = re.search(
            r"## Responsibilities\s*(.*?)(?=\n## |\Z)", body, re.DOTALL
        )
        role = re.search(r"# Role\s*(.*?)(?=\n## |\Z)", body, re.DOTALL)
        focused_body = " ".join(
            match.group(1).strip() for match in (role, responsibilities) if match
        )
    else:
        focused_body = body
    source = "{} {} {} {}".format(
        entry["name"], entry["description"], headings, focused_body
    )
    tokens = [
        token for token in re.findall(r"[a-z][a-z0-9+#.-]{2,}", source.casefold())
        if token not in STOP_WORDS and not token.isdigit()
    ]
    features = Counter(tokens)
    features.update(f"{left}_{right}" for left, right in zip(tokens, tokens[1:]))
    return features


def _cosine(left: dict[str, float], right: dict[str, float]) -> float:
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    if not left_norm or not right_norm:
        return 0.0
    shared = left.keys() & right.keys()
    return sum(left[key] * right[key] for key in shared) / (left_norm * right_norm)


def _load_entries(root: Path, kind: str) -> list[dict[str, Any]]:
    directory, pattern = ("skills", "SKILL.md") if kind == "skill" else ("agents", "*.md")
    paths, _ = _markdown_files(root / directory, pattern)
    entries = []
    for path in paths:
        try:
            entry = _validate_entry(path, kind)
            entry["path"] = path.relative_to(root).as_posix()
            entries.append(entry)
        except (OSError, UnicodeError, ValueError, TypeError, AttributeError):
            continue
    return entries


def _rank_pairs(
    entries: list[dict[str, Any]], kind: str, threshold: float, top: int
) -> tuple[list[dict[str, Any]], int, int]:
    """Return only the best pairs while counting every pair above threshold."""
    if len(entries) < 2:
        return [], 0, 0
    counters = [_features(entry, kind) for entry in entries]
    document_frequency: Counter[str] = Counter()
    for features in counters:
        document_frequency.update(features.keys())
    total = len(entries)
    vectors: list[dict[str, float]] = []
    for features in counters:
        denominator = sum(features.values()) or 1
        vectors.append({
            term: (count / denominator) * (math.log((total + 1) / (document_frequency[term] + 1)) + 1)
            for term, count in features.items()
        })

    # Keep a bounded heap instead of materializing O(n^2) pair dictionaries.
    # Higher similarity wins; lexical ID order breaks ties deterministically.
    heap: list[tuple[float, tuple[int, ...], dict[str, Any]]] = []
    review_count = 0
    pair_count = 0
    for left_index, left in enumerate(entries):
        for right_index in range(left_index + 1, len(entries)):
            right = entries[right_index]
            score = _cosine(vectors[left_index], vectors[right_index])
            pair_count += 1
            if score >= threshold:
                review_count += 1
            pair = {
                "left_id": left["id"],
                "left_path": left["path"],
                "right_id": right["id"],
                "right_path": right["path"],
                "similarity": round(score, 4),
                "review_required": score >= threshold,
            }
            tie_key = tuple(-ord(char) for char in f"{left['id']}\\0{right['id']}") + (1,)
            candidate = (score, tie_key, pair)
            if len(heap) < top:
                heapq.heappush(heap, candidate)
            elif candidate[:2] > heap[0][:2]:
                heapq.heapreplace(heap, candidate)

    pairs = [item[2] for item in heap]
    pairs.sort(key=lambda item: (-item["similarity"], item["left_id"], item["right_id"]))
    return pairs, review_count, pair_count


def semantic_overlap_report(root: Path, threshold: float = 0.24, top: int = 30) -> dict[str, Any]:
    """Return same-kind lexical similarity candidates for human review."""
    if not 0.0 <= threshold <= 1.0:
        raise ValueError("threshold must be between 0 and 1")
    if top < 1:
        raise ValueError("top must be at least 1")
    root = root.resolve()
    skills = _load_entries(root, "skill")
    agents = _load_entries(root, "agent")
    skill_pairs, skill_review_count, skill_pair_count = _rank_pairs(skills, "skill", threshold, top)
    agent_pairs, agent_review_count, agent_pair_count = _rank_pairs(agents, "agent", threshold, top)
    return {
        "method": "tf-idf cosine similarity over filtered unigrams and adjacent bigrams",
        "threshold": threshold,
        "note": "Candidates are triage signals, not duplicate findings; review task boundaries and outputs manually.",
        "skills_scanned": len(skills),
        "agents_scanned": len(agents),
        "skill_candidates": skill_pairs,
        "agent_candidates": agent_pairs,
        "skill_review_queue_count": skill_review_count,
        "agent_review_queue_count": agent_review_count,
        "skill_pairs_compared": skill_pair_count,
        "agent_pairs_compared": agent_pair_count,
    }


def main() -> int:
    parser = argparse.ArgumentParser(prog="skills-for-all-semantic-audit")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--threshold", type=float, default=0.32)
    parser.add_argument("--top", type=int, default=30)
    args = parser.parse_args()
    print(json.dumps(semantic_overlap_report(args.root, args.threshold, args.top), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
