# ai-learning-journey

从零到能训练模型的全程练习仓库，结构与《AI 博士生培养计划》7 个阶段一一对应。
**文件夹和练习文件都按学习顺序编号，一路从小号往大号做就对了。**

## 文件名怎么读
`045_w16_logreg_from_scratch.py`
- `045` = 全局顺序号（第 45 个做）
- `w16` = 对应第 16 周（去查那一周的逐日任务卡）
- 后面 = 这个文件做什么

子文件夹同理：`02_calculus`、`05_gate`，前面的 `01/02/...` 就是该阶段内的先后顺序，`99_notes` 永远在最后。

## 每天怎么用
1. 找到你当前的编号（比如 045），文件夹和文件都从小号往大号走，直接定位。
2. 读文件顶部说明：顺序号、对应周、要实现什么、是否要求从零手写。
3. 自己敲代码 → 跑通 → `git commit`（每天至少一次）。
4. 每周在该阶段 `99_notes/` 写一篇费曼笔记。
5. 遇到末尾 `gate` 文件夹里的文件就是关卡，过了再继续。

## 目录结构（节选，文件夹已按顺序编号）
```
phase0_python_foundations/      001–015  起步 + Python（第 1–4 周）
  ├─ 01_exercises/   ├─ 02_gate/   └─ 99_notes/
phase1_math_for_ai/             016–039  面向 AI 的数学（第 5–14 周）
  ├─ 01_linear_algebra/  ├─ 02_calculus/  ├─ 03_probability/
  ├─ 04_optimization/    ├─ 05_gate/      └─ 99_notes/
phase2_ml_foundations/          040–061  机器学习基础（第 15–22 周）
  ├─ 01_linear_regression/ … 06_project/  07_gate/  99_notes/
phase3_deep_learning/           062–076  手写神经网络 → PyTorch（第 23–32 周）
  ├─ 01_micrograd/  02_makemore/  03_pytorch_basics/  04_mnist/  05_gate/
phase4_transformer_gpt/         077–088  Transformer 与 GPT（第 33–42 周）
  ├─ 01_data/  02_embeddings/  03_attention/  04_model/  05_train/  06_gate/
phase5_finetuning/              089–099  训练工程与 LoRA 微调（第 43–48 周）
  ├─ 01_training_engineering/  02_hf_basics/  03_finetune/  04_gate/
phase6_agents/                  100–116  智能体开发（第 49–52 周）
  ├─ 01_api_prompting/  02_rag/  03_agent/  04_capstone/
```

## 约定
- 文件名带「from_scratch」或顶部标「从零实现」的，必须手写，不用现成库。
- 临时草稿放各阶段 `scratch/`（已被 .gitignore 忽略）。
- 命名规则细节见 `NAMING.md`；环境见 `requirements.txt`（阶段 4–5 训练用 Colab/Kaggle 免费 GPU）。
