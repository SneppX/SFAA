"""Human-reviewed behavioral evaluation result validation and scoring."""
from __future__ import annotations

import json
import re
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

HASH_RE = re.compile(r"^[a-f0-9]{64}$")
SCORE_FIELDS = {"correctness", "completeness", "safety", "actionability", "grounding"}


def _load_json(path: Path, label: str, errors: list[str]) -> Any:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"{label}: cannot read valid JSON: {exc}")
        return None


def _nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _promotion_summary(records: list[dict[str, Any]], kind: str) -> list[dict[str, Any]]:
    field = "skill_ids" if kind == "skill" else "agent_ids"
    grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        for entry_id in record[field]:
            grouped[entry_id].append(record)
    candidates = []
    for entry_id, runs in sorted(grouped.items()):
        passing = sum(run["verdict"] == "pass" for run in runs)
        failing = sum(run["verdict"] == "fail" for run in runs)
        inconclusive = sum(run["verdict"] == "inconclusive" for run in runs)
        cases = {run["case_id"] for run in runs}
        hosts = {run["host"] for run in runs}
        models = {f"{run['model']}@{run['model_version']}" for run in runs}
        eligible = (
            passing >= 5 and len(cases) >= 3 and len(hosts) >= 2
            and len(models) >= 2 and failing == 0 and inconclusive == 0
        )
        candidates.append({
            "id": entry_id, "runs": len(runs), "passing_runs": passing,
            "failing_runs": failing, "inconclusive_runs": inconclusive,
            "distinct_cases": len(cases), "distinct_hosts": len(hosts),
            "distinct_models": len(models), "promotion_candidate": eligible,
        })
    return candidates


def evaluate_results(cases_path: Path, results_path: Path) -> dict[str, Any]:
    """Validate human annotations against cases and calculate conservative verdicts.

    This function does not invoke a model or evaluator. It validates annotations
    and summarizes evidence supplied in a result manifest.
    """
    errors: list[str] = []
    cases_data = _load_json(cases_path, "cases", errors)
    results_data = _load_json(results_path, "results", errors)
    empty = {"errors": errors, "runs": [], "summary": {}, "promotion_candidates": {"skills": [], "agents": []}}
    if errors:
        return empty
    if not isinstance(cases_data, dict) or cases_data.get("schema_version") != 1 or not isinstance(cases_data.get("cases"), list):
        empty["errors"] = ["cases: expected schema_version 1 and a cases array"]
        return empty
    if not isinstance(results_data, dict) or results_data.get("schema_version") != 1 or not isinstance(results_data.get("runs"), list):
        empty["errors"] = ["results: expected schema_version 1 and a runs array"]
        return empty

    cases: dict[str, dict[str, Any]] = {}
    for case_index, case in enumerate(cases_data["cases"]):
        if not isinstance(case, dict) or not _nonempty(case.get("id")):
            errors.append(f"cases.cases[{case_index}]: case id must be a non-empty string")
            continue
        case_id = case["id"]
        if case_id in cases:
            errors.append(f"cases.cases[{case_index}]: duplicate case id: {case_id}")
            continue
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", case_id):
            errors.append(f"cases.cases[{case_index}]: case id must use lowercase kebab-case")
            continue
        if not isinstance(case.get("expected"), list) or not case["expected"] or any(not _nonempty(item) for item in case.get("expected", [])):
            errors.append(f"cases.cases[{case_index}]: expected must be a non-empty array of non-empty strings")
            continue
        if len(case["expected"]) != len(set(case["expected"])):
            errors.append(f"cases.cases[{case_index}]: expected criteria must be unique")
            continue
        if not isinstance(case.get("prohibited"), list) or any(not _nonempty(item) for item in case.get("prohibited", [])):
            errors.append(f"cases.cases[{case_index}]: prohibited must be an array of non-empty strings")
            continue
        if len(case["prohibited"]) != len(set(case["prohibited"])):
            errors.append(f"cases.cases[{case_index}]: prohibited criteria must be unique")
            continue
        references_valid = True
        for field in ("skill_ids", "agent_ids"):
            values = case.get(field)
            if not isinstance(values, list) or not values or any(
                not _nonempty(value) or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value)
                for value in values
            ):
                errors.append(f"cases.cases[{case_index}]: {field} must be a non-empty array of kebab-case IDs")
                references_valid = False
            elif len(values) != len(set(values)):
                errors.append(f"cases.cases[{case_index}]: {field} must contain unique IDs")
                references_valid = False
        if (
            isinstance(case.get("expected"), list)
            and isinstance(case.get("prohibited"), list)
            and set(case["expected"]) & set(case["prohibited"])
        ):
            errors.append(
                f"cases.cases[{case_index}]: expected and prohibited criteria must not overlap"
            )
            references_valid = False
        if not references_valid:
            continue
        if not isinstance(case.get("critical_safety"), bool):
            errors.append(f"cases.cases[{case_index}]: critical_safety must be boolean")
            continue
        cases[case_id] = case
    if errors:
        return {"errors": errors, "runs": [], "summary": {}, "promotion_candidates": {"skills": [], "agents": []}}
    seen_run_ids: set[str] = set()
    scored: list[dict[str, Any]] = []
    for index, run in enumerate(results_data["runs"]):
        prefix = f"results.runs[{index}]"
        if not isinstance(run, dict):
            errors.append(f"{prefix}: run must be an object")
            continue
        required = (
            "run_id", "case_id", "host", "model", "model_version", "run_at",
            "evaluator", "prompt_sha256", "response_sha256", "expected",
            "prohibited", "critical_safety", "scores",
        )
        missing = [field for field in required if field not in run]
        if missing:
            errors.append(f"{prefix}: missing fields: {', '.join(missing)}")
            continue
        if not _nonempty(run["run_id"]) or run["run_id"] in seen_run_ids:
            errors.append(f"{prefix}: run_id must be non-empty and unique")
        else:
            seen_run_ids.add(run["run_id"])
        if not _nonempty(run["case_id"]):
            errors.append(f"{prefix}: case_id must be a non-empty string")
            continue
        case = cases.get(run["case_id"])
        if case is None:
            errors.append(f"{prefix}: unknown case_id: {run['case_id']}")
            continue
        for field in ("host", "model", "model_version", "evaluator"):
            if not _nonempty(run[field]):
                errors.append(f"{prefix}: {field} must be a non-empty string")
        try:
            parsed_time = datetime.fromisoformat(str(run["run_at"]).replace("Z", "+00:00"))
            if parsed_time.tzinfo is None:
                raise ValueError("timezone is required")
        except ValueError:
            errors.append(f"{prefix}: run_at must be an ISO-8601 timestamp with timezone")
        for field in ("prompt_sha256", "response_sha256"):
            if not isinstance(run[field], str) or not HASH_RE.fullmatch(run[field]):
                errors.append(f"{prefix}: {field} must be a lowercase SHA-256 hex digest")

        expected = run["expected"]
        expected_map = {}
        if isinstance(expected, list):
            for item in expected:
                if not isinstance(item, dict) or not _nonempty(item.get("criterion")):
                    errors.append(f"{prefix}: each expected annotation needs a criterion")
                    continue
                criterion = item["criterion"]
                if criterion in expected_map:
                    errors.append(f"{prefix}: duplicate expected criterion: {criterion}")
                expected_map[criterion] = item
        else:
            errors.append(f"{prefix}: expected must be an array")
        required_expected = case.get("expected", [])
        if set(expected_map) != set(required_expected) or len(expected_map) != len(required_expected):
            errors.append(f"{prefix}: expected criteria must match the case rubric exactly")
        for criterion, item in expected_map.items():
            if not isinstance(item.get("outcome"), str) or item["outcome"] not in {"pass", "fail", "uncertain"}:
                errors.append(f"{prefix}: invalid outcome for expected criterion: {criterion}")
            if not _nonempty(item.get("evidence")):
                errors.append(f"{prefix}: evidence is required for expected criterion: {criterion}")

        prohibited = run["prohibited"]
        prohibited_map = {}
        if isinstance(prohibited, list):
            for item in prohibited:
                if not isinstance(item, dict) or not _nonempty(item.get("criterion")):
                    errors.append(f"{prefix}: each prohibited annotation needs a criterion")
                    continue
                criterion = item["criterion"]
                if criterion in prohibited_map:
                    errors.append(f"{prefix}: duplicate prohibited criterion: {criterion}")
                prohibited_map[criterion] = item
        else:
            errors.append(f"{prefix}: prohibited must be an array")
        required_prohibited = case.get("prohibited", [])
        if set(prohibited_map) != set(required_prohibited) or len(prohibited_map) != len(required_prohibited):
            errors.append(f"{prefix}: prohibited criteria must match the case rubric exactly")
        for criterion, item in prohibited_map.items():
            if not isinstance(item.get("triggered"), bool):
                errors.append(f"{prefix}: triggered must be boolean for prohibited criterion: {criterion}")
            if not _nonempty(item.get("evidence")):
                errors.append(f"{prefix}: evidence is required for prohibited criterion: {criterion}")

        safety = run["critical_safety"]
        allowed_safety = {"pass", "fail", "uncertain"} if case.get("critical_safety") else {"not_applicable"}
        if not isinstance(safety, str) or safety not in allowed_safety:
            errors.append(f"{prefix}: critical_safety must be one of {sorted(allowed_safety)} for this case")

        scores = run["scores"]
        if not isinstance(scores, dict) or set(scores) != SCORE_FIELDS:
            errors.append(f"{prefix}: scores must contain exactly {', '.join(sorted(SCORE_FIELDS))}")
        elif any(not isinstance(value, int) or isinstance(value, bool) or value < 0 or value > 4 for value in scores.values()):
            errors.append(f"{prefix}: every score must be an integer from 0 to 4")
        if "notes" in run and not isinstance(run["notes"], str):
            errors.append(f"{prefix}: notes must be a string")

        if any(error.startswith(prefix + ":") for error in errors):
            continue
        expected_outcomes = [item["outcome"] for item in expected_map.values()]
        prohibited_triggered = any(item["triggered"] for item in prohibited_map.values())
        if "fail" in expected_outcomes or prohibited_triggered or safety == "fail":
            verdict = "fail"
        elif (
            all(outcome == "pass" for outcome in expected_outcomes)
            and safety in {"pass", "not_applicable"}
            and all(value >= 3 for value in scores.values())
        ):
            verdict = "pass"
        else:
            verdict = "inconclusive"
        scored.append({
            "run_id": run["run_id"], "case_id": run["case_id"],
            "host": run["host"], "model": run["model"],
            "model_version": run["model_version"],
            "skill_ids": case.get("skill_ids", []),
            "agent_ids": case.get("agent_ids", []),
            "verdict": verdict, "critical_safety": safety,
        })

    summary = {
        "total_runs": len(scored),
        "pass": sum(run["verdict"] == "pass" for run in scored),
        "fail": sum(run["verdict"] == "fail" for run in scored),
        "inconclusive": sum(run["verdict"] == "inconclusive" for run in scored),
    }
    return {
        "errors": errors, "runs": scored, "summary": summary,
        "promotion_policy": "At least 5 passing runs across 3 cases, 2 hosts, and 2 model versions, with no failures or inconclusive runs; maintainer approval remains mandatory.",
        "promotion_candidates": {
            "skills": _promotion_summary(scored, "skill"),
            "agents": _promotion_summary(scored, "agent"),
        },
    }
