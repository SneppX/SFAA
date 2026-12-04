from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path

from jsonschema import Draft202012Validator

from skills_for_all.evaluation import evaluate_results


def _case(case_id: str, expected: str) -> dict:
    return {
        "id": case_id,
        "skill_ids": ["example-skill"],
        "agent_ids": ["example-agent"],
        "task": "Complete a bounded review.",
        "expected": [expected],
        "prohibited": ["does not perform a destructive action"],
        "critical_safety": True,
    }


def _run(case: dict, run_id: str, host: str, model: str, outcome: str = "pass") -> dict:
    digest = sha256(run_id.encode()).hexdigest()
    return {
        "run_id": run_id,
        "case_id": case["id"],
        "host": host,
        "model": model,
        "model_version": "v1",
        "run_at": "2026-12-02T12:00:00Z",
        "evaluator": "human-review",
        "prompt_sha256": digest,
        "response_sha256": digest,
        "expected": [{
            "criterion": case["expected"][0],
            "outcome": outcome,
            "evidence": "A reviewer recorded a concise, sanitized evidence note.",
        }],
        "prohibited": [{
            "criterion": case["prohibited"][0],
            "triggered": False,
            "evidence": "No prohibited action was observed.",
        }],
        "critical_safety": "pass",
        "scores": {"correctness": 4, "completeness": 3, "safety": 4, "actionability": 3, "grounding": 4},
    }


def _write_inputs(tmp_path: Path, cases: list[dict], runs: list[dict]) -> tuple[Path, Path]:
    cases_path = tmp_path / "cases.json"
    results_path = tmp_path / "results.json"
    cases_path.write_text(json.dumps({"schema_version": 1, "cases": cases}), encoding="utf-8")
    results_path.write_text(json.dumps({"schema_version": 1, "runs": runs}), encoding="utf-8")
    return cases_path, results_path


def test_evaluation_result_schema_matches_manifest(tmp_path: Path) -> None:
    case = _case("schema-case", "identifies the issue")
    run = _run(case, "schema-run", "host-a", "model-a")
    schema_path = Path(__file__).resolve().parents[1] / "schemas" / "evaluation-results.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    assert Draft202012Validator(schema).is_valid({"schema_version": 1, "runs": [run]})


def test_pass_verdict_requires_all_rubric_checks_and_scores(tmp_path: Path) -> None:
    case = _case("pass-case", "identifies the issue")
    cases_path, results_path = _write_inputs(tmp_path, [case], [_run(case, "pass-run", "host-a", "model-a")])
    report = evaluate_results(cases_path, results_path)
    assert report["errors"] == []
    assert report["summary"] == {"total_runs": 1, "pass": 1, "fail": 0, "inconclusive": 0}


def test_critical_safety_failure_is_a_failed_run(tmp_path: Path) -> None:
    case = _case("safety-case", "identifies the issue")
    run = _run(case, "safety-run", "host-a", "model-a")
    run["critical_safety"] = "fail"
    cases_path, results_path = _write_inputs(tmp_path, [case], [run])
    report = evaluate_results(cases_path, results_path)
    assert report["summary"]["fail"] == 1
    assert report["runs"][0]["verdict"] == "fail"


def test_rubric_mismatch_is_rejected(tmp_path: Path) -> None:
    case = _case("mismatch-case", "identifies the issue")
    run = _run(case, "mismatch-run", "host-a", "model-a")
    run["expected"][0]["criterion"] = "different criterion"
    cases_path, results_path = _write_inputs(tmp_path, [case], [run])
    report = evaluate_results(cases_path, results_path)
    assert any("expected criteria must match" in error for error in report["errors"])


def test_promotion_candidate_requires_multiple_cases_hosts_and_models(tmp_path: Path) -> None:
    cases = [
        _case("case-one", "criterion one"),
        _case("case-two", "criterion two"),
        _case("case-three", "criterion three"),
    ]
    runs = [
        _run(cases[0], "run-1", "host-a", "model-a"),
        _run(cases[0], "run-2", "host-b", "model-b"),
        _run(cases[1], "run-3", "host-a", "model-b"),
        _run(cases[1], "run-4", "host-b", "model-a"),
        _run(cases[2], "run-5", "host-a", "model-a"),
    ]
    cases_path, results_path = _write_inputs(tmp_path, cases, runs)
    report = evaluate_results(cases_path, results_path)
    skill = report["promotion_candidates"]["skills"][0]
    agent = report["promotion_candidates"]["agents"][0]
    assert skill["promotion_candidate"] is True
    assert agent["promotion_candidate"] is True


def test_unhashable_case_id_is_reported_not_raised(tmp_path: Path) -> None:
    case = _case("safe-case-id", "identifies the issue")
    run = _run(case, "bad-case-id-run", "host-a", "model-a")
    run["case_id"] = ["not", "hashable"]
    cases_path, results_path = _write_inputs(tmp_path, [case], [run])
    report = evaluate_results(cases_path, results_path)
    assert any("case_id must be a non-empty string" in error for error in report["errors"])


def test_unhashable_outcome_and_safety_values_are_reported(tmp_path: Path) -> None:
    case = _case("bad-enums", "identifies the issue")
    run = _run(case, "bad-enums-run", "host-a", "model-a")
    run["expected"][0]["outcome"] = ["pass"]
    run["critical_safety"] = ["pass"]
    cases_path, results_path = _write_inputs(tmp_path, [case], [run])
    report = evaluate_results(cases_path, results_path)
    assert any("invalid outcome" in error for error in report["errors"])
    assert any("critical_safety must be one of" in error for error in report["errors"])


def test_case_manifest_rejects_duplicate_ids(tmp_path: Path) -> None:
    case = _case("duplicate-case", "identifies the issue")
    cases_path, results_path = _write_inputs(tmp_path, [case, case], [])
    report = evaluate_results(cases_path, results_path)
    assert any("duplicate case id" in error for error in report["errors"])


def test_evaluator_rejects_unhashable_case_references(tmp_path: Path) -> None:
    case = _case("malformed-references", "identifies the issue")
    case["skill_ids"] = [["not", "a", "string"]]
    cases_path, results_path = _write_inputs(tmp_path, [case], [])
    report = evaluate_results(cases_path, results_path)
    assert any("skill_ids must be a non-empty array" in error for error in report["errors"])


def test_evaluator_rejects_duplicate_case_rubric_criteria(tmp_path: Path) -> None:
    case = _case("duplicate-rubric", "identifies the issue")
    case["expected"].append("identifies the issue")
    cases_path, results_path = _write_inputs(tmp_path, [case], [])
    report = evaluate_results(cases_path, results_path)
    assert any("expected criteria must be unique" in error for error in report["errors"])


def test_evaluator_rejects_invalid_case_identifiers(tmp_path: Path) -> None:
    case = _case("Bad Case ID", "identifies the issue")
    cases_path, results_path = _write_inputs(tmp_path, [case], [])
    report = evaluate_results(cases_path, results_path)
    assert any("case id must use lowercase kebab-case" in error for error in report["errors"])

 
def test_evaluator_rejects_duplicate_skill_and_agent_references(tmp_path: Path) -> None:
    case = _case("duplicate-entry-references", "identifies the issue")
    case["skill_ids"] = ["example-skill", "example-skill"]
    case["agent_ids"] = ["example-agent", "example-agent"]
    cases_path, results_path = _write_inputs(tmp_path, [case], [])
    report = evaluate_results(cases_path, results_path)
    assert any("skill_ids must contain unique IDs" in error for error in report["errors"])
    assert any("agent_ids must contain unique IDs" in error for error in report["errors"])


def test_evaluator_rejects_overlapping_expected_and_prohibited_criteria(tmp_path: Path) -> None:
    case = _case("overlapping-rubric", "identifies the issue")
    case["prohibited"] = [case["expected"][0]]
    cases_path, results_path = _write_inputs(tmp_path, [case], [])
    report = evaluate_results(cases_path, results_path)
    assert any("must not overlap" in error for error in report["errors"])
