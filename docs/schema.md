# Schema & Loading Guide

Releases: `public10-20261230-en` (English, default) and `public10-20261230-zh` (bilingual source). Schema version: `medweavebench.public-examples.v2`.

| Configuration | File | Rows | Primary Key |
| --- | --- | ---: | --- |
| `tasks` (default, EN) | `data/public10-20261230-en/tasks.jsonl` | 10 | `release_id`, `example_id` |
| `model_outputs` (EN) | `data/public10-20261230-en/model_outputs.jsonl` | 90 | `release_id`, `example_id`, `model` |
| `tasks_zh` (ZH) | `data/public10-20261230-zh/tasks.jsonl` | 10 | `release_id`, `example_id` |
| `model_outputs_zh` (ZH) | `data/public10-20261230-zh/model_outputs.jsonl` | 90 | `release_id`, `example_id`, `model` |

All English and source-language configurations share strictly symmetric schemas (24 columns for `tasks*`; 23 columns for `model_outputs*`).

## Task Fields

- `prompt`: Task instruction supplied during answer generation.
- `case_context`: 25 structured synthetic case fields delivered via patient-scoped FHIR tools.
- `scoring_prompt`, `scoring_case_context`: Task inputs used for second-round grading.
- `rubrics`, `generation_rubrics`: Case-specific criteria (`PASS` = 1.0, `PARTIAL` = 0.5, `FAIL` = 0.0, equal weights).
- `scoring_policy`: Category score mapping and aggregation rule.
- `reference_answers`: Existing reference text variants and SHA-256 hashes (illustrative; not independently validated full-credit solutions).
- `ideal_completion`: `null`.
- `version_note`, `version_explanation`: Generation vs. grading version provenance.
- `translation_provenance`: Translation/source provenance statement.

## Model Output & Grading Fields

- `submission_artifacts`: Final submitted clinical note text and file SHA-256 (empty list for the 2 empty submissions).
- `score`: Valid task score in `[0, 1]` (multiply by 100 for 0–100 displays); `null` for the 3 unscored records.
- `criteria`: Per-criterion categories, semantic verdicts, judge rationales, and answer quotes.

## Local Validation

```bash
python3 scripts/read_examples.py
```

Verifies row counts, schema field symmetry, score invariants (87 valid / 3 unscored / 3 zeros / 2 empty zeros), zero untranslated CJK in English configs, and exact SHA-256 agreement across all artifact files.
