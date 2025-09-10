# Evaluation

We use golden tests in `/prompts/use-cases/<slug>/tests/golden.jsonl` and a tiny evaluator to check:
- JSON validity & schema compliance
- Single-problem focus
- 3-step core model presence
- Actionability of the slice
- No UI+DB coupling

Append results in `/prompts/use-cases/<slug>/evals/YYYY-MM-DD_results.json`.
