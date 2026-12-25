# Search Quality Evaluator

A small, transparent portfolio project demonstrating a repeatable way to evaluate search results against a user's query.

> Portfolio demonstration only. It does not access a live search engine, represent RWS guidelines, or claim professional rating experience.

## What it demonstrates
- Interpreting the user's likely intent from a query
- Rating result relevance using a documented rubric
- Checking source trust, freshness and locale fit
- Recording concise evidence-based rationales
- Producing reproducible JSON reports
- Running automated tests

## Quick start
Requires Python 3.9+; no third-party packages needed.

```bash
python evaluator.py data/sample_tasks.json --output report.json
python -m unittest discover -s tests -v
```

## Scoring rubric (0–5 each)
- **Relevance (40%)**: Does the result satisfy the query's intent?
- **Credibility (25%)**: Is the publisher identifiable and authoritative for this topic?
- **Freshness (20%)**: Is the content current enough for the query?
- **Locale fit (15%)**: Does it match the requested language/region?

Weighted score is converted to a 0–100 score. The tool also flags low-confidence cases where required metadata is missing. A score is a decision aid, not a substitute for human judgement.

## Example output
The CLI writes one JSON object per task containing:
- query and task id
- ranked results with component scores
- weighted score
- rating label
- rationale and uncertainty flags

## How to extend
1. Add new tasks to `data/sample_tasks.json`.
2. Keep rationales specific to the query and visible evidence.
3. Add edge cases to `tests/`.
4. Compare two independent ratings and document disagreements.

## Suggested GitHub description
A lightweight Python portfolio project for structured search-result relevance and quality evaluation using an explicit rubric, evidence-based rationales, JSON reports and unit tests.
