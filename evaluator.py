"""Transparent rubric-based search result evaluator (portfolio demo)."""
import argparse
import json
from pathlib import Path

WEIGHTS = {
    "relevance": 0.40,
    "credibility": 0.25,
    "freshness": 0.20,
    "locale_fit": 0.15,
}
VALID_SCORE = range(0, 6)

def validate_result(result):
    missing = [k for k in ("title", "url", "relevance", "credibility", "freshness", "locale_fit")
               if k not in result]
    if missing:
        raise ValueError(f"Missing required fields: {', '.join(missing)}")
    for key in WEIGHTS:
        if not isinstance(result[key], int) or result[key] not in VALID_SCORE:
            raise ValueError(f"{key} must be an integer from 0 to 5")
    return True

def evaluate_result(result):
    validate_result(result)
    weighted = sum(result[k] * weight for k, weight in WEIGHTS.items())
    score = round(weighted * 20, 1)
    flags = []
    if not result.get("evidence"):
        flags.append("missing_evidence_note")
    if result["credibility"] <= 1:
        flags.append("verify_source_identity")
    if result["freshness"] <= 1:
        flags.append("check_date_or_freshness")
    if result["locale_fit"] <= 1:
        flags.append("possible_locale_mismatch")

    if score >= 85:
        label = "Highly relevant"
    elif score >= 70:
        label = "Relevant"
    elif score >= 50:
        label = "Partially relevant"
    elif score >= 30:
        label = "Weakly relevant"
    else:
        label = "Not relevant"

    return {
        "title": result["title"],
        "url": result["url"],
        "component_scores": {k: result[k] for k in WEIGHTS},
        "weighted_score": score,
        "rating": label,
        "rationale": result.get("rationale", ""),
        "evidence": result.get("evidence", ""),
        "uncertainty_flags": flags,
    }

def evaluate_task(task):
    if "task_id" not in task or "query" not in task or "results" not in task:
        raise ValueError("Each task requires task_id, query and results")
    evaluated = [evaluate_result(r) for r in task["results"]]
    evaluated.sort(key=lambda item: item["weighted_score"], reverse=True)
    return {
        "task_id": task["task_id"],
        "query": task["query"],
        "evaluated_results": evaluated,
        "method_note": "Scores are illustrative rubric outputs, not ground-truth relevance labels."
    }

def main():
    parser = argparse.ArgumentParser(description="Evaluate sample search results with a transparent rubric.")
    parser.add_argument("input", type=Path, help="Path to JSON task file")
    parser.add_argument("--output", type=Path, default=Path("report.json"))
    args = parser.parse_args()
    tasks = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(tasks, list):
        raise SystemExit("Input must be a JSON array of tasks.")
    report = [evaluate_task(task) for task in tasks]
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"Evaluated {len(report)} task(s). Report saved to {args.output}")

if __name__ == "__main__":
    main()
