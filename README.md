<p align="center">
  <a href="https://huggingface.co/datasets/Tom-wentao/MedWeaveBench"><img src="https://img.shields.io/badge/Dataset-MedWeaveBench-1B3455?style=flat-square" alt="Dataset MedWeaveBench"/></a>
  <a href="https://github.com/tomwentao/MedWeaveBench"><img src="https://img.shields.io/badge/GitHub-repository-24292F?style=flat-square&logo=github" alt="GitHub repository"/></a>
</p>

# MedWeaveBench: Clinical Workflow Evaluation Benchmark for Medical AI Agents

**[中文说明](README.zh-CN.md)**

MedWeaveBench is a benchmark for evaluating medical AI agents across interconnected, multi-step clinical workflows—from patient record retrieval and interpretation of laboratory findings to care planning, safety checks, and internally consistent clinical documentation.

The complete benchmark comprises **193 physician-authored synthetic clinical cases**, **774 interconnected subtasks**, and **1,214 case-specific scoring criteria** spanning **45 clinical department labels**, evaluated across **9 frontier AI models** (1,737 model–case pairs). All cases were created by senior physicians informed by real clinical scenarios, without reproducing identifiable patient records.

To preserve evaluation integrity and prevent data contamination, **this public release includes a 10-case downloadable subset** (in English by default, alongside bilingual source records) together with all 9 models' submitted notes and criterion-level grades (90 output records). The remaining **183 cases** and raw execution traces are maintained as a held-out private evaluation suite.

## Dataset Contents (Downloadable Subset)

| Configuration / Material | Contents | Rows |
| --- | --- | ---: |
| [`tasks` (default, EN)](data/public10-20261230-en/tasks.jsonl) | 10 representative cases: task prompts, 25 structured case fields, case-specific rubrics, and existing reference notes | 10 |
| [`model_outputs` (EN)](data/public10-20261230-en/model_outputs.jsonl) | All 9 models' final submitted clinical notes and second-round criterion-level grades | 90 |
| [`tasks_zh` (ZH)](data/public10-20261230-zh/tasks.jsonl) | Original bilingual source task records with strictly symmetric schema | 10 |
| [`model_outputs_zh` (ZH)](data/public10-20261230-zh/model_outputs.jsonl) | Original bilingual source model submissions and criterion-level grades | 90 |
| [Interactive case browser](index.html) | Inspect all 10 cases, rubrics, and model evaluations locally in a browser | — |
| [Schema guide](docs/schema.md) | Field definitions, scoring policy, and loading instructions | — |

Across the 90 downloadable model output records, 88 are nonempty submissions and 2 are validated empty submissions, yielding **87 scored records** and **3 unscored records (`null`)**. The 3 zero scores are included in the 87 scored records (2 deterministic empty-submission zeros). All 9 models are retained for every case.

## Evaluation Setup

**Harbor** orchestrates the isolated Docker task environments, local FHIR record interface (`Patient`, `Encounter`, `DocumentReference`), agent execution, and independent grading. All 9 evaluated models operated through the **Terminus2** harness (`terminus-2` and its `Terminus2FullTerminal` extension), with runs capped at 20 minutes and 30 interaction turns.

Reported scores come from **second-round `gpt-6-sol` grading** of the retained model submissions. Each criterion scores 100 (`PASS`), 50 (`PARTIAL`), or 0 (`FAIL`), averaged with equal weights within each case and equal case weights across the benchmark. Hybrid criteria combine programmatic checks with judge assessment and retain the lower score.

Scores measure fulfillment of explicit case-specific requirements rather than readiness for real-world clinical deployment. Existing reference answers are provided to illustrate task expectations and are not independently validated full-credit solutions. Because the grading model (`gpt-6-sol`) shares the GPT family with one evaluated model (`gpt-6.1-sol`), potential family or style preference cannot be ruled out; independent clinical expert review and cross-family judge validation remain important next steps.

## Overall Model Results (Full Benchmark · 180 Shared Cases)

The rankings below reflect the **180 cases** in the full 193-case benchmark on which all 9 models received valid scores (1,620 model–case pairs, including 29 validated empty-submission zeros). They are **not** computed from the 10-case downloadable subset alone. Across all 193 cases (1,737 pairs), 1,723 pairs are scored and 14 are unscored.

![Mean scores on the 180 shared cases](assets/model-scores-en.png)

![Summary table across shared 180 and all 193 cases](assets/summary-table-en.png)

## Subset Selection & Versioning

One case was selected from each of the 10 most frequent source department labels using a deterministic seed and SHA-256 hash—strictly independent of model scores (see [selection-method.json](docs/selection-method.json)). The 10 cases illustrate task design and grading depth and do not estimate full-benchmark rankings.

Records distinguish generation-time inputs from grading-time inputs (`demo-002`, `demo-003`, and `demo-004` add supplementary literature access before second-round grading; case fields and rubrics are identical across all 10 cases). See [version-notes.md](docs/version-notes.md).

## Quick Start

Verify counts, JSON schema compliance, score integrity, and SHA-256 content hashes locally:

```bash
python3 scripts/read_examples.py
```

Expected output:

```json
{"en": {"tasks": 10, "outputs": 90, "valid": 87, "missing": 3, "zeros": 3, "empty_zeros": 2}, "zh": {"tasks": 10, "outputs": 90, "valid": 87, "missing": 3, "zeros": 3, "empty_zeros": 2}}
```

Load directly with Hugging Face `datasets` (English is the default configuration; bilingual original configs are available as `tasks_zh` and `model_outputs_zh`):

```python
from datasets import load_dataset

repo = "Tom-wentao/MedWeaveBench"
tasks = load_dataset(repo, "tasks", split="sample")
outputs = load_dataset(repo, "model_outputs", split="sample")

# Optional: load original bilingual source records
tasks_zh = load_dataset(repo, "tasks_zh", split="sample")
outputs_zh = load_dataset(repo, "model_outputs_zh", split="sample")
```

## Full Benchmark Access & Contact

The full **193-case benchmark**, private held-out evaluation suite, and custom clinical evaluation services are available upon request. Third-party clinical guidelines are referenced by source links only; full texts are not redistributed.

For full dataset access, licensing, or evaluation collaboration inquiries, please contact us via [Hugging Face Community](https://huggingface.co/datasets/Tom-wentao/MedWeaveBench/discussions).
