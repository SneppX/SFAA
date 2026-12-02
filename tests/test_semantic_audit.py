from __future__ import annotations

from pathlib import Path

import pytest

from skills_for_all.semantic_audit import semantic_overlap_report


def _skill(root: Path, name: str, description: str, body: str) -> None:
    path = root / "skills" / "engineering" / name / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\nname: {name}\ndescription: {description}\nlicense: CC-BY-4.0\n"
        f"metadata:\n  id: {name}\n  version: '1.0.0'\n---\n# {name}\n\n{body}\n",
        encoding="utf-8",
    )


def test_semantic_audit_ranks_related_skill_workflows(tmp_path: Path) -> None:
    _skill(
        tmp_path, "kubernetes-pod-scheduling",
        "Analyze Kubernetes pod placement, resource requests, affinity, and topology spread.",
        "Inspect pending pod events, node allocatable capacity, taints, tolerations, and scheduler decisions.",
    )
    _skill(
        tmp_path, "cluster-workload-placement",
        "Diagnose Kubernetes workload placement, resource requests, node affinity, and topology constraints.",
        "Inspect scheduler events, node capacity, taints, tolerations, and pod distribution across zones.",
    )
    _skill(
        tmp_path, "cryptographic-key-rotation",
        "Rotate signing keys, validate trust chains, and revoke compromised credentials.",
        "Plan key version transitions, verification windows, and recovery from compromised signing keys.",
    )
    report = semantic_overlap_report(tmp_path, threshold=0.12, top=10)
    assert report["skills_scanned"] == 3
    assert report["skill_candidates"]
    assert report["skill_candidates"][0]["left_id"] == "cluster-workload-placement"
    assert report["skill_candidates"][0]["right_id"] == "kubernetes-pod-scheduling"
    assert report["skill_candidates"][0]["review_required"] is True
    assert report["skill_review_queue_count"] >= 1


def test_semantic_audit_validates_threshold_and_top(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="threshold"):
        semantic_overlap_report(tmp_path, threshold=1.1)
    with pytest.raises(ValueError, match="top"):
        semantic_overlap_report(tmp_path, top=0)


def _agent(root: Path, name: str, description: str, responsibilities: str) -> None:
    path = root / "agents" / "engineering" / f"{name}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\nid: {name}\nname: {name}\ndescription: {description}\n"
        f"status: experimental\nskills:\n  required: [sample-skill]\ntools:\n  allow: []\n  deny: [secret-access, production-write]\n"
        f"---\n# Role\nOwn the specialist workflow.\n\n## Responsibilities\n{responsibilities}\n\n"
        "## Operating procedure\n1. Clarify scope.\n2. Inspect evidence.\n3. Deliver findings.\n",
        encoding="utf-8",
    )


def test_semantic_audit_uses_agent_responsibilities_not_shared_boilerplate(tmp_path: Path) -> None:
    _agent(
        tmp_path, "api-quota-specialist",
        "Design API quotas and rate limiting for multi-tenant services.",
        "- Select token bucket and sliding-window quota algorithms.\n- Test tenant isolation and burst handling.",
    )
    _agent(
        tmp_path, "api-rate-limit-engineer",
        "Engineer API rate limits and quota enforcement for multi-tenant systems.",
        "- Select token bucket and sliding-window quota algorithms.\n- Test tenant isolation and burst handling.",
    )
    _agent(
        tmp_path, "firmware-power-engineer",
        "Optimize embedded firmware power states and wake scheduling.",
        "- Measure sleep-state residency and wake latency.\n- Validate power budgets across device modes.",
    )
    report = semantic_overlap_report(tmp_path, threshold=0.12, top=10)
    assert report["agent_candidates"]
    assert report["agent_candidates"][0]["left_id"] == "api-quota-specialist"
    assert report["agent_candidates"][0]["right_id"] == "api-rate-limit-engineer"
    assert report["agent_candidates"][0]["review_required"] is True


def test_semantic_audit_bounds_pair_memory_and_counts_full_review_queue(tmp_path: Path) -> None:
    for name in ("first-skill", "second-skill", "third-skill", "fourth-skill"):
        _skill(
            tmp_path,
            name,
            "Analyze reproducible workflow reliability and validation evidence.",
            "Inspect failure modes, verify recovery behavior, and document measurable results.",
        )
    report = semantic_overlap_report(tmp_path, threshold=0.01, top=1)
    assert len(report["skill_candidates"]) == 1
    assert report["skill_pairs_compared"] == 6
    assert report["skill_review_queue_count"] == 6


def test_semantic_audit_pair_ranking_is_deterministic(tmp_path: Path) -> None:
    for name in ("alpha-skill", "beta-skill", "gamma-skill"):
        _skill(tmp_path, name, "Analyze distributed systems reliability.", "Inspect retries, timeouts, and recovery.")
    first = semantic_overlap_report(tmp_path, threshold=0.0, top=3)
    second = semantic_overlap_report(tmp_path, threshold=0.0, top=3)
    assert first["skill_candidates"] == second["skill_candidates"]
