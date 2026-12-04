from __future__ import annotations

import json
from pathlib import Path

from skills_for_all.coverage import coverage_report


def test_coverage_report_counts_skills_and_mapped_agent_families(tmp_path: Path) -> None:
    (tmp_path / "catalog").mkdir()
    (tmp_path / "skills" / "productivity" / "calendar-planning").mkdir(parents=True)
    (tmp_path / "skills" / "productivity" / "calendar-planning" / "SKILL.md").write_text("---\nname: calendar-planning\n---\n", encoding="utf-8")
    (tmp_path / "agents" / "automation").mkdir(parents=True)
    (tmp_path / "agents" / "automation" / "calendar-planner.md").write_text("---\nid: calendar-planner\n---\n", encoding="utf-8")
    targets = {
        "skills": {"total": 10, "by_category": {"productivity": 10}},
        "agents": {"total": 10, "by_family": {"automation": 10}},
        "current_milestone": {"skills": 1, "agents": 1},
    }
    mapping = {"schema_version": 1, "directories": {"automation": "automation"}}
    (tmp_path / "catalog" / "targets.json").write_text(json.dumps(targets), encoding="utf-8")
    (tmp_path / "catalog" / "agent-directory-map.json").write_text(json.dumps(mapping), encoding="utf-8")

    report = coverage_report(tmp_path)
    assert report["errors"] == []
    assert report["skills"]["total"] == 1
    assert report["agents"]["total"] == 1
    assert report["agents"]["by_family"][0]["category"] == "automation"


def test_coverage_report_detects_unmapped_agent_directories(tmp_path: Path) -> None:
    (tmp_path / "catalog").mkdir()
    (tmp_path / "agents" / "unknown").mkdir(parents=True)
    (tmp_path / "agents" / "unknown" / "specialist.md").write_text("---\nid: specialist\n---\n", encoding="utf-8")
    targets = {"skills": {"total": 0, "by_category": {}}, "agents": {"total": 0, "by_family": {}}, "current_milestone": {"skills": 0, "agents": 1}}
    mapping = {"schema_version": 1, "directories": {}}
    (tmp_path / "catalog" / "targets.json").write_text(json.dumps(targets), encoding="utf-8")
    (tmp_path / "catalog" / "agent-directory-map.json").write_text(json.dumps(mapping), encoding="utf-8")

    report = coverage_report(tmp_path)
    assert any("missing family mapping" in error for error in report["errors"])


def test_coverage_report_rejects_non_object_configuration(tmp_path: Path) -> None:
    (tmp_path / "catalog").mkdir()
    (tmp_path / "catalog" / "targets.json").write_text("[]", encoding="utf-8")
    (tmp_path / "catalog" / "agent-directory-map.json").write_text("{}", encoding="utf-8")
    report = coverage_report(tmp_path)
    assert any("must be JSON objects" in error for error in report["errors"])


def test_coverage_report_rejects_invalid_target_allocations(tmp_path: Path) -> None:
    (tmp_path / "catalog").mkdir()
    targets = {
        "skills": {"total": 3, "by_category": {"systems": -1}},
        "agents": {"total": 2, "by_family": {"systems": "two"}},
        "current_milestone": {"skills": 0, "agents": 0},
    }
    mapping = {"directories": {"systems": "systems"}}
    (tmp_path / "catalog" / "targets.json").write_text(json.dumps(targets), encoding="utf-8")
    (tmp_path / "catalog" / "agent-directory-map.json").write_text(json.dumps(mapping), encoding="utf-8")
    report = coverage_report(tmp_path)
    assert any("non-negative integer" in error for error in report["errors"])


def test_coverage_report_counts_nested_agent_files(tmp_path: Path) -> None:
    (tmp_path / "catalog").mkdir()
    agent_dir = tmp_path / "agents" / "systems" / "kernel"
    agent_dir.mkdir(parents=True)
    (agent_dir / "kernel-engineer.md").write_text("---\nid: kernel-engineer\n---\n", encoding="utf-8")
    targets = {
        "skills": {"total": 0, "by_category": {}},
        "agents": {"total": 1, "by_family": {"systems": 1}},
        "current_milestone": {"skills": 0, "agents": 1},
    }
    mapping = {"directories": {"systems": "systems"}}
    (tmp_path / "catalog" / "targets.json").write_text(json.dumps(targets), encoding="utf-8")
    (tmp_path / "catalog" / "agent-directory-map.json").write_text(json.dumps(mapping), encoding="utf-8")
    report = coverage_report(tmp_path)
    assert report["errors"] == []
    assert report["agents"]["total"] == 1
