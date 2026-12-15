# 数学建模竞赛工作流 · 个人自用 V3.1

这里记录我在 DeepSeek Harness 中使用的六阶段数学建模竞赛技能。新项目从 `1start-mathmodel` 启动，已有项目可以直接调用对应阶段的技能。

| Skill | 用途 |
| --- | --- |
| [1start-mathmodel](skills/1start-mathmodel/SKILL.md) | 确认参赛和排版偏好，生成工作计划和任务清单。 |
| [2analysis-modeling](skills/2analysis-modeling/SKILL.md) | 拆解赛题，检查数据，定义假设、变量、模型、约束和求解策略。 |
| [3coding-visual](skills/3coding-visual/SKILL.md) | 编写可复现代码，运行求解并生成结果报告和数据图表。 |
| [4drawio](skills/4drawio/SKILL.md) | 用 DrawIO 绘制技术路线图、流程图和模型结构图。 |
| [5writing](skills/5writing/SKILL.md) | 根据建模报告和求解结果撰写论文，提供 Typst 和 LaTeX 模板。 |
| [6verity](skills/6verity/SKILL.md) | 检查各子问答案、图表和数值一致性、代码复现与提交格式。 |

## V3.1 如何判断一问已完成

按原有六阶段工作。开题先查会改变选择的外部参数。全量求解前先排除不可能成立的路线，按题目真正要求的结果验算。后问改变方案时，检查能否在相同情景下重新计算前问指标。保留模板、章序和编译流程。简单计算照常复算即可，不强制创新或额外报告。

关键检验改变结论时，逐问核对修正后的答案能否满足原题。使用[关联复核表](skills/_references/reasoning_review.md)时，Q 是任务，H 是待检验的判断。关键关联默认写 `Q1`，仅探索的关联写 `Q1?`。旧版普通编号按关键处理。原始记录保留，复核用副本。若某项处置未落实，脚本指出对应的 H/Q 编号。可选探索失败可以撤回，必答项缺证则返回求解。验收时先独立读题找反例，再查原始证据。脚本通过只说明记录关联完整。

## 使用方式

可以直接让智能体读取对应阶段的技能文件，也可以把技能安装到目标平台配置的技能目录。

```bash
bash install.sh /path/to/agent/skills
```

六个技能共用一份[数学建模规范参考](skills/_references/math_modeling_norms.md)。从仓库复制技能时请保留目录结构，以便解析相对路径。

六阶段技能和模板源自 [MathModelAgent v0.0.23](https://github.com/jihe520/MathModelAgent/releases/tag/v0.0.23)。

## 个人版的使用约定

默认交付完整成稿。姓名、学校、联系方式、指导教师、队号及签字可留空。保留相应版面，不自动查找个人资料。论文成稿与报名提交分开验收。

开题时先记录规则、模板和交付范围。建模与求解随题目调整，论文的必备页面、章节顺序和排版参数跟随选定模板。已有稿件直接续做。数据图、非数据图、三线表和论文润色按对象调用相应技能，避免多轮重复改写。

### 直接使用

可以把下面这段话和题面、附件、当届规则一起交给智能体，把方括号里的内容换成实际情况。

> 读取本仓库 skills/1start-mathmodel/SKILL.md，完成[竞赛、题号及交付范围]。优先沿用[项目或指定模板]。先确认赛制、章节、计页范围与各问的必交内容，已有决定不要重复询问。自主选择有证据支持的方法。交付前逐问对照结果文件和摘要，复算关键结果，编译并逐页检查 PDF。列出尚未核实的事项。

### 新建工作副本

以下命令在仓库根目录执行，仅适用于没有现稿的新项目。目标目录必须尚不存在。示例选用国赛 LaTeX 模板，实际项目按语言和赛制更换模板键。

```bash
python3 skills/5writing/scripts/prepare_paper.py zh/cumcm-latex project/paper
```

模板库原件不变。三个英文 LaTeX 模板和长三角 LaTeX 模板只在新建副本时修复已知宏语法错误。改用官方模板或已有稿件时直接使用其真实入口，不对它们运行初始化脚本。

### 核对结构

替换样稿后再运行下例。原始示例包含占位符，预期会被拦截。将题数换成题面的实际值。未编号或合并任务仍需按正文逐项检查。

```bash
bash skills/6verity/scripts/writing_check.sh --paper-dir project/paper \
  --template-main skills/5writing/templates/zh/cumcm-latex/main.tex \
  --problem-count 3
```

`--template-main` 使用独立基准，比较直接引用的固定章序和部分显式样式声明。按问分文件时，`--problem-count` 检查连续的 problem1 至 problemN。手写目录、动态宏、合章内各小问、图表语义、真实结果和赛制合规性仍由第六阶段对照实际产物验收。脚本不会改论文。若当届模板要求有变化，先核实和记录依据，使用对应基准，勿为通过检查删改正文。

### 回归测试

需 Bash 和 Python 3.9 或更新版本。全量编译另需具备模板所需宏包和字体的 XeLaTeX、Typst。部分 LaTeX 模板使用 macOS 字体配置。

```bash
python3 tests/test_workflow.py
RUN_TEMPLATE_BUILDS=1 python3 tests/test_workflow.py
```

第一条在临时目录测试原件保护、固定章序、动态题数、两种引擎的图片路径和样例残留等情况。第二条额外试编译所有模板工作副本。通过测试表明工作流的这些检查可运行，不能代替具体论文的最终验收。

## 保守求解与回退

默认让所有问题先有可复核的主解。第一问若是基础计算，按题面直接算，若其结论会影响后文，先检查单位、定义与传播误差。可选改进不占用必要答题和成稿时间，无须每问都做。可选试验失败即退回可靠版本，主解自身被反例推翻时必须先修正。检验、证明最优或比较方案若属于题目要求，不能因时间紧而改为可选。

## 从题面推断评阅关注点

第二、三阶段共用[建模思路与对照检验](skills/_references/model_selection.md)。真实题目的小型示例见 [2024 B 题的两个建模判断](examples/decision_probe.md)。运行 `python3 examples/decision_probe.py` 可复核。案例用于练习，不构成任何一届未公开的评分标准。

专项复盘可参考[可核对表](skills/_references/reasoning_review.md)。[2023 B 问题三局部案例](examples/survey/derivation.md)包含验证前的预期、边界证明、一个被推翻的猜测和可执行复核。未限定测线方向时的最短性不在该案例证明范围内。

```bash
python3 examples/survey/probe.py
python3 skills/2analysis-modeling/scripts/check_reasoning.py examples/survey/plan.md examples/survey/review.md --root examples/survey
python3 -m unittest discover -s tests
```
