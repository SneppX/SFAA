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
