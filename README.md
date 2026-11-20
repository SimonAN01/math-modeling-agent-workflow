# 数学建模竞赛工作流 · 个人自用

这里记录我在 DeepSeek Harness 中使用的六阶段数学建模竞赛技能。新项目从 `1start-mathmodel` 启动，已有项目可以直接调用对应阶段的技能。

| Skill | 用途 |
| --- | --- |
| [1start-mathmodel](skills/1start-mathmodel/SKILL.md) | 确认参赛和排版偏好，生成工作计划和任务清单。 |
| [2analysis-modeling](skills/2analysis-modeling/SKILL.md) | 拆解赛题，检查数据，定义假设、变量、模型、约束和求解策略。 |
| [3coding-visual](skills/3coding-visual/SKILL.md) | 编写可复现代码，运行求解并生成结果报告和数据图表。 |
| [4drawio](skills/4drawio/SKILL.md) | 用 DrawIO 绘制技术路线图、流程图和模型结构图。 |
| [5writing](skills/5writing/SKILL.md) | 根据建模报告和求解结果撰写论文，提供 Typst 和 LaTeX 模板。 |
| [6verity](skills/6verity/SKILL.md) | 检查各子问答案、图表和数值一致性、代码复现与提交格式。 |

## 使用方式

可以直接让智能体读取对应阶段的技能文件，也可以把技能安装到目标平台配置的技能目录。

```bash
bash install.sh /path/to/agent/skills
```

六个技能共用一份[数学建模规范参考](skills/_references/math_modeling_norms.md)。从仓库复制技能时请保留目录结构，以便解析相对路径。

六阶段技能和模板源自 [MathModelAgent v0.0.23](https://github.com/jihe520/MathModelAgent/releases/tag/v0.0.23)。
