<p align="center">
  <a href="https://huggingface.co/datasets/Tom-wentao/MedWeaveBench"><img src="https://img.shields.io/badge/Dataset-MedWeaveBench-1B3455?style=flat-square" alt="Dataset MedWeaveBench"/></a>
  <a href="https://github.com/tomwentao/MedWeaveBench"><img src="https://img.shields.io/badge/GitHub-repository-24292F?style=flat-square&logo=github" alt="GitHub repository"/></a>
</p>

# MedWeaveBench：面向多步骤临床工作流的医疗 AI Agent 评测基准

**[English](README.md)**

MedWeaveBench 是面向医疗 AI Agent 的多步骤临床工作流评测基准，围绕同一患者病例端到端评测信息检索、检验与临床发现解读、诊疗方案制定、安全边界核查与临床文书输出的一致性。

完整基准包含 **193 道由多家医院高级临床医师编写的合成临床病例**、**774 个连续子任务**与 **1,214 项病例专属评分标准**，覆盖 **45 个原始科室标签**，并在 **9 个前沿模型**上完成评测（共 1,737 个模型×病例对）。全部病例均不对应真实患者病历，不包含任何可识别患者信息。

为保障基准评测公正性并防止数据污染，**本仓库公开发布完整基准中的 10 道可下载代表性子集**（默认提供英文版，并同步保留双语原版）及全部 9 个模型的提交文书与逐项判分（90 条记录）。其余 **183 道病例**与原始运行轨迹作为私有保留评测集维护。

## 公开子集内容

| 配置 / 材料 | 内容 | 条数 |
| --- | --- | ---: |
| [`tasks`（默认，EN）](data/public10-20261230-en/tasks.jsonl) | 10 道代表性病例：任务指令、25 项结构化病例字段、逐题评分标准及既有参考答案 | 10 |
| [`model_outputs`（EN）](data/public10-20261230-en/model_outputs.jsonl) | 全部 9 个模型的最终提交文书与第二轮逐项判分依据 | 90 |
| [`tasks_zh`（ZH）](data/public10-20261230-zh/tasks.jsonl) | 与英文版字段完全对称的双语原版任务记录 | 10 |
| [`model_outputs_zh`（ZH）](data/public10-20261230-zh/model_outputs.jsonl) | 双语原版模型提交文书与逐项判分记录 | 90 |
| [本地病例浏览器](index.html) | 下载仓库后在浏览器中查阅 10 题全貌与逐项评分 | — |
| [字段与读取说明](docs/schema.zh-CN.md) | 数据结构、计分规则与加载方式 | — |

90 条可下载模型记录包含 88 份非空提交和 2 份有效空提交，共 **87 个有效分**、**3 个未评分（`null`）**；3 个零分已包含在 87 个有效分内（含 2 个空提交规则零分）。每道病例均完整保留 9 个模型的评测记录。

## 评测框架与计分规则

**Harbor** 负责隔离 Docker 任务环境、本地 FHIR 病历接口（`Patient`、`Encounter`、`DocumentReference`）、Agent 执行与独立评分调度。9 个模型均通过 **Terminus2** 执行器（`terminus-2` 及 `Terminus2FullTerminal` 扩展）作答，单题上限为 20 分钟与 30 轮交互。

本仓库结果采用 **`gpt-6-sol` 对既有提交答卷的第二轮评分**。单项评分标准按 100（`PASS`）/ 50（`PARTIAL`）/ 0（`FAIL`）计分，题内各条款等权平均、各题等权汇总；混合条款结合程序校验与裁判模型判定，取二者较低分。

分数用于衡量模型对明确临床要求的完成度，不构成真实临床部署准入证明。既有参考答案仅作任务说明，并非经独立验证的满分标准答案。由于裁判模型（`gpt-6-sol`）与其中一个参赛模型（`gpt-6.1-sol`）同属 GPT 系列，尚不能排除同家族表达风格偏好；引入独立临床专家评审与跨模型家族裁判交叉验证是后续重点工作。

## 九模型总榜成绩（完整基准 · 共同 180 题）

下图展示完整 193 题基准中九个模型均获有效分的 **共同 180 题** 成绩（共 1,620 项，含 29 个空提交规则零分），并非 10 题公开子集均分。全量 193 题（1,737 项）共产生 1,723 个有效分与 14 个未评分项。

![共同180题九模型均分](assets/model-scores-en.png)

![共同180题与全量193题成绩汇总表](assets/summary-table-en.png)

## 子集抽样与版本说明

10 道公开子集从题量最多的 10 个原始科室标签中按固定种子与 SHA-256 各抽取 1 题，选样过程严格不依赖模型分数（详见 [selection-method.json](docs/selection-method.json)）。公开子集用于展示任务设计与评分粒度，不可替代完整基准排名。

数据明确区分模型作答输入与二轮评分输入（`demo-002`、`demo-003`、`demo-004` 在评分版补充了文献入口，10 题的病例字段与评分标准原文在两版本间完全一致），详见 [version-notes.zh-CN.md](docs/version-notes.zh-CN.md)。

## 快速校验与加载

在仓库根目录执行校验脚本，核验双语条目数、评分口径与全部文件 SHA-256：

```bash
python3 scripts/read_examples.py
```

使用 Hugging Face `datasets` 加载（默认配置为英文版，亦可通过 `tasks_zh` / `model_outputs_zh` 读取双语原版）：

```python
from datasets import load_dataset

repo = "Tom-wentao/MedWeaveBench"
tasks = load_dataset(repo, "tasks", split="sample")
outputs = load_dataset(repo, "model_outputs", split="sample")

# 可选：加载双语原版
tasks_zh = load_dataset(repo, "tasks_zh", split="sample")
outputs_zh = load_dataset(repo, "model_outputs_zh", split="sample")
```

## 获取完整版基准与联系我们

完整 **193 题评测基准**、私有保留集评测及定制化临床评估合作可通过联系我们申请获取。第三方临床指南仅提供来源链接，不随仓库分发全文。

如需获取完整数据集、了解许可条款或开展合作评测，请通过 [Hugging Face Community](https://huggingface.co/datasets/Tom-wentao/MedWeaveBench/discussions) 联系我们。
