# 字段与读取说明

数据版本：`public10-20261230-en`（英文，默认）与 `public10-20261230-zh`（双语原版）；字段规范：`medweavebench.public-examples.v2`。

| 配置 | 文件 | 行数 | 主键 |
| --- | --- | ---: | --- |
| `tasks`（默认，EN） | `data/public10-20261230-en/tasks.jsonl` | 10 | `release_id`、`example_id` |
| `model_outputs`（EN） | `data/public10-20261230-en/model_outputs.jsonl` | 90 | `release_id`、`example_id`、`model` |
| `tasks_zh`（ZH） | `data/public10-20261230-zh/tasks.jsonl` | 10 | `release_id`、`example_id` |
| `model_outputs_zh`（ZH） | `data/public10-20261230-zh/model_outputs.jsonl` | 90 | `release_id`、`example_id`、`model` |

英文配置与原版配置保持完全对称的字段结构（任务表 24 列，模型输出表 23 列）。

## 任务字段

- `prompt`：模型作答时收到的任务指令。
- `case_context`：通过患者隔离 FHIR 接口提供的 25 项结构化合成病例字段。
- `scoring_prompt`、`scoring_case_context`：第二轮评分使用的任务输入。
- `rubrics`、`generation_rubrics`：逐题评分标准（`PASS` = 1.0、`PARTIAL` = 0.5、`FAIL` = 0.0，等权）。
- `reference_answers`：既有参考答案文本与 SHA-256（用于说明任务要求，非独立验证的满分标准答案）。
- `ideal_completion`：`null`。
- `version_note`、`version_explanation`：作答版与评分版资料差异说明（详见[版本说明](version-notes.zh-CN.md)）。
- `translation_provenance`：语言版本与来源说明。

## 答卷与评分字段

- `submission_artifacts`：最终提交的临床文书文本及文件 SHA-256（2 条空提交记录为空列表）。
- `score`：0–1 区间有效分（百分制乘 100）；3 条未评分记录为 `null`。
- `criteria`：逐项评分等级、语义判定、裁判理由与答卷引文。

## 本地校验

```bash
python3 scripts/read_examples.py
```

校验双语配置的条目数、字段对称性、评分口径（87 有效 / 3 未评分 / 3 零分 / 2 空提交零分）、英文版零中文残余以及全部文件 SHA-256 一致性。
