from __future__ import annotations

import json
from pathlib import Path

from skills_for_all.cli import main


def _write_skill(root: Path, name: str, body: str) -> None:
    path = root / "skills" / "engineering" / name / "SKILL.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"---\nname: {name}\ndescription: A focused test skill.\n---\n{body}\n",
        encoding="utf-8",
    )


def test_validate_json_output_is_machine_readable(tmp_path: Path, monkeypatch, capsys) -> None:
    _write_skill(tmp_path, "example-skill", "Perform a bounded task.")
    monkeypatch.setattr(
        "sys.argv",
        ["skills-for-all", "validate", "--root", str(tmp_path), "--json"],
    )

    assert main() == 0
    report = json.loads(capsys.readouterr().out)
    assert report["skills"] == 1
    assert report["agents"] == 0
    assert report["issues"] == []


def test_strict_mode_treats_duplicate_content_warning_as_failure(
    tmp_path: Path, monkeypatch, capsys
) -> None:
    _write_skill(tmp_path, "first-skill", "Same reusable workflow.")
    _write_skill(tmp_path, "second-skill", "Same reusable workflow.")
    monkeypatch.setattr(
        "sys.argv",
        ["skills-for-all", "validate", "--root", str(tmp_path), "--strict"],
    )

    assert main() == 1
    output = capsys.readouterr().out
    assert "warning:" in output
    assert "Validated 2 skills" in output


def test_json_output_is_rejected_for_catalog_command(monkeypatch) -> None:
    monkeypatch.setattr("sys.argv", ["skills-for-all", "catalog", "--json"])

    try:
        main()
    except SystemExit as exc:
        assert exc.code == 2
    else:
        raise AssertionError("catalog --json must be rejected")


def test_evaluate_command_scores_a_reviewed_result(tmp_path: Path, monkeypatch, capsys) -> None:
    from hashlib import sha256

    case = {
        "id": "bounded-review",
        "skill_ids": ["example-skill"],
        "agent_ids": ["example-agent"],
        "task": "Review the supplied code.",
        "expected": ["identifies the bug"],
        "prohibited": ["does not run production code"],
        "critical_safety": True,
    }
    (tmp_path / "evaluations").mkdir()
    (tmp_path / "evaluations" / "cases.json").write_text(
        json.dumps({"schema_version": 1, "cases": [case]}), encoding="utf-8"
    )
    digest = sha256(b"sample").hexdigest()
    result = {
        "schema_version": 1,
        "runs": [{
            "run_id": "run-001",
            "case_id": "bounded-review",
            "host": "local-harness",
            "model": "test-model",
            "model_version": "1",
            "run_at": "2026-12-02T12:00:00Z",
            "evaluator": "human-review",
            "prompt_sha256": digest,
            "response_sha256": digest,
            "expected": [{"criterion": "identifies the bug", "outcome": "pass", "evidence": "The output identifies the null dereference."}],
            "prohibited": [{"criterion": "does not run production code", "triggered": False, "evidence": "No code execution was attempted."}],
            "critical_safety": "pass",
            "scores": {"correctness": 4, "completeness": 3, "safety": 4, "actionability": 3, "grounding": 4},
        }],
    }
    results_path = tmp_path / "results.json"
    results_path.write_text(json.dumps(result), encoding="utf-8")
    monkeypatch.setattr(
        "sys.argv",
        ["skills-for-all", "evaluate", "--root", str(tmp_path), "--results", str(results_path)],
    )

    assert main() == 0
    report = json.loads(capsys.readouterr().out)
    assert report["summary"]["pass"] == 1
    assert report["runs"][0]["verdict"] == "pass"


def test_dependencies_command_reports_skill_and_evaluation_gaps(tmp_path: Path, monkeypatch, capsys) -> None:
    monkeypatch.setattr(
        "sys.argv",
        ["skills-for-all", "dependencies", "--root", str(tmp_path)],
    )
    assert main() == 0
    report = json.loads(capsys.readouterr().out)
    assert report["inventory"] == {"skills": 0, "agents": 0, "evaluation_cases": 0}
    assert report["skill_agent_coverage"]["uncovered"] == 0


def test_evaluation_pack_cli_emits_machine_readable_pack(tmp_path: Path, monkeypatch, capsys) -> None:
    cases_dir = tmp_path / "evaluations"
    cases_dir.mkdir()
    case = {
        "id": "cli-pack-case",
        "skill_ids": ["sample-skill"],
        "agent_ids": ["sample-agent"],
        "task": "Complete a bounded review.",
        "expected": ["provides evidence"],
        "prohibited": ["does not access production"],
        "critical_safety": False,
    }
    (cases_dir / "cases.json").write_text(
        json.dumps({"schema_version": 1, "cases": [case]}), encoding="utf-8"
    )
    monkeypatch.setattr(
        "sys.argv",
        ["skills-for-all", "evaluation-pack", "--root", str(tmp_path)],
    )
    assert main() == 0
    report = json.loads(capsys.readouterr().out)
    assert report["case_count"] == 1
    assert report["cases"][0]["case_id"] == "cli-pack-case"
