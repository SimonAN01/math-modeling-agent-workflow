---
name: 5writing
description: "数学建模竞赛论文撰写阶段，支持 Typst 和 LaTeX 双引擎。根据 ANALYSIS_MODELING_REPORT.md、RESULTS_REPORT.md 和 figures/*.pdf 选择比赛模板、排版引擎、组织章节，并在论文正文中按章节直接插入图表。"
allowed-tools: Bash(*), Read, Write, Edit, Grep, Glob, Agent, WebSearch, WebFetch
---

# 竞赛论文撰写（Typst / LaTeX）

本 skill 承接 `3coding-visual` 和 `4drawio`。前序阶段只提供真实数据、图表 PDF 和记录文件；本阶段负责选择比赛模板和排版引擎、组织论文结构，并决定每张图表放入哪个章节。

**Typst 引擎**下可在已安装时调用 typst-author 辅助语法检查；**LaTeX 引擎**参考本文件末尾的"LaTeX 写作要点"小节。

## 数学建模规范参考

如需领域判断，读取 `../_references/math_modeling_norms.md` 中的“论文写作”“图表与可视化”和“非数据图工具选择”小节。该文件只作为规范知识库，论文结构仍按比赛模板和当前赛题内容决定。

## 结论的证据范围

在原模板对应小问内，把关键结果与最有区分力的验证放在一起。说明相邻规格是否合格、换一批对象误差如何变化或新方案在同一情景下改善多少。按实际证据选择，保持摘要、正文、表格与附件的适用范围一致。情景测算不可写成实测，候选集最优不可扩大到全局。主答案缺证则退回求解，可选改进无效则撤下主张。内部检查记录和评阅猜测不写入论文。仅做排版时保护原有研究内容。

## 模板族

本技能内捆绑的模板位于：

```text
templates/zh/<竞赛>/main.typ         # Typst 模板
templates/zh/<竞赛>-latex/main.tex   # LaTeX 模板
templates/en/<竞赛>/main.typ         # Typst 模板
templates/en/<竞赛>-latex/main.tex   # LaTeX 模板
```

**LaTeX 模板覆盖范围**：所有中文模板和英文模板均已提供 LaTeX 版本（`-latex` 后缀），使用 xelatex 编译。

支持的中文模板（Typst + LaTeX 双版本）：

```text
apmcm, changsanjiao, cumcm, default, diangongbei, dongsansheng,
huashubei, huaweibei, huazhongbei, mathorcup, mcm, shuweibei, stats, wuyibei
```

华为杯、华中杯、五一杯统一使用 `huaweibei`、`huazhongbei`、`wuyibei` 作为模板。

支持的英文模板（Typst + LaTeX 双版本）：

```text
apmcm, default, mcm
```

论文中的计算结论必须追溯到 `reports/RESULTS_REPORT.md` 与真实的结果文件、表格或作图数据。核对情景、单位和精度，禁止据图目测编数或另换舍入口径。


## 工作流

### 步骤 0：锁定体例

先核对当届规则、用户给定模板、项目现稿和 `plan.md`。已确认的排版引擎直接沿用。缺省且无模板限制时使用 LaTeX。只有实质冲突或无法确定赛道时才澄清。保留当届强制的承诺页、摘要页、匿名要求、页数范围和 AI 声明，不照抄旧模板中的年份、队号或历史规则。

成品论文默认允许身份栏留空。保留标签、横线、表格行高、页眉位置及签字空间，清除模板的示例学校、人名、电话、队号及文档元数据中的样例作者。不得代签或虚构信息。已有原稿勿覆盖，按用户要求在副本处理。题号和实际论文标题必须填写。不要在论文中加“个人信息待补”等说明。

### 步骤 1：选择语言和模板

直出流程若已在开题时准备并试编译工作副本，就直接复用。原有工程在其入口上改正文，先保存可回退副本，绝不覆盖已有 `paper/`。首次使用用户提供的模板时原样复制。没有指定模板才用上表中的匹配项。例如国赛常用 `zh/cumcm-latex`，英文 MCM/ICM 常用 `en/mcm-latex`，英文 APMCM 可用 `en/apmcm`。核实实际语言、赛道和年份，目录名不能代替规则核对。

### 步骤 2：准备工作副本

新项目使用捆绑模板时，从项目根目录运行以下示例。将模板键换成已确认的选项，`SKILL_DIR` 是本技能目录。

```bash
python3 "$SKILL_DIR/scripts/prepare_paper.py" zh/cumcm-latex paper
```

脚本复制整套模板，拒绝覆盖已有目录。仅对已知四套 LaTeX 模板的项目副本修正目录宏或中文命令分隔符，并打印变更。模板缺失时先查安装路径、用户材料和官方来源；可以继续整理内容，不能擅自用通用空白文档代替指定模板。

以实际入口和渲染结果记录基准。保留文档类、字体字号、页边距、行距、页眉页脚、标题层级与编号、图表题注、公式编号、参考文献和附录机制。先试编译模板，再填正文。超页时先压缩重复论述与冗余图表，禁止缩小字号、改页边距、删必需章节或隐藏附录。

### 步骤 3：构建图表规划

在写正文各节之前，根据 `figures/*.pdf`、`reports/RESULTS_REPORT.md`，以及 `reports/DRAWIO_REPORT.md`（如果存在）构建图表规划：

```text
图表规划
fig_roadmap.pdf -> 引言/问题重述
fig_flow_q1.pdf -> 问题一模型构建
fig_flow_q2.pdf -> 问题二模型构建
fig_pipeline.pdf -> 数据预处理/方法节
结果图 -> 对应的结果节
```

普通 Typst 图片相对引用它的源文件，编译根需覆盖项目图表目录。常规 XeLaTeX 在 `paper/` 编译时，以编译工作目录解析图片路径，子文件由 `\input` 引入也用 `../figures/`。使用模板自己的图形宏、路径设置和浮动策略。若模板未加载 `graphicx`，只在工作副本补齐必要依赖。

**Typst 引擎**图片插入：

```typst
#figure(
  image("../../figures/fig_q1_error_dist.pdf", width: 85%),
  caption: [问题一预测误差分布],
)
```

**LaTeX 引擎**图片插入：

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.85\textwidth]{../figures/fig_q1_error_dist.pdf}
  \caption{问题一预测误差分布}
  \label{fig:q1_error}
\end{figure}
```

英文论文使用英文图注。

### 步骤 4：撰写各节

**章序、标题级别和页面结构以所选模板实际入口为准。** 先列出实际渲染顺序，再逐节填充。检查入口内联内容、章节引用、辅助宏和手写目录。切勿按目录下文件名批量重建论文。替换样例题目、数据、结果、文献和附录代码，保留模板要求的固定文字及空白签字栏。

| 体例 | 必须保留的组织方式 |
| --- | --- |
| 国赛、华中杯、华为杯 | 问题重述 → 问题分析 → 模型假设 → 符号说明 → 逐问建模与求解 → 灵敏度分析 → 模型评价。保留独立的灵敏度和评价章节。 |
| 长三角、电工杯、华数杯、MathorCup、五一杯及东三省 | 按原入口保留重述、分析、假设、符号、分问求解与评价。灵敏度按模板归入对应章节。东三省保留独立摘要文件。华数杯 Typst 的符号表由入口导入。 |
| 数维杯、中文默认模板 | 数维杯按实际入口保留独立摘要或内联章节、原附录组织。中文默认模板沿用重述、假设、符号、分问求解、灵敏度和评价。 |
| 统计建模 | 引言 → 方法 → 数据 → 分析 → 结果 → 结论。保留统计论文结构。 |
| MCM、APMCM、英文默认模板 | 沿用原有前置页、英文标题层级和方法／结果组织。按实际目录安排各任务、检验、优缺点和结论。逐项核对手写目录页码。 |

**不同引擎的同名模板可能采用不同结构。** 英文 APMCM、中文五一杯和数维杯的 Typst 版本在入口写正文，不能只改 `sections/`。合并章节的模板在章节内部覆盖每问。按问题分章时只增减问题段并同步后续编号、交叉引用和目录，保留固定章序。

#### 逐节写作要求

- 问题重述交代对象、已知条件与所求。问题分析逐问说明难点、为什么用该方法，以及前一问的什么输出会进入下一问。
- 假设说明依据、适用条件及其在模型中的作用。符号表统一符号、含义和单位，向量、下标、集合及无量纲量保持一致。
- 每问依次交代建模思路、数学表达与推导、求解步骤、实际结果、检验和对题目的回答。模板将模型与求解分章时按题号前后对应，不强行改标题。每个小问都给出可定位的答案。
- 公式在首次使用处解释变量、条件和作用。图题在下、表题在上，沿用模板的三线表与编号规范。引出图表要说明比较目的，随后指出关键差异、原因与结论，避免重复报数。参考 `../math-modeling-text-object-integration/SKILL.md` 和 `../math-modeling-three-line-tables/SKILL.md` 相关部分。
- 灵敏度写明扰动依据、范围、指标变化和结论稳定性。评价说明方法优势、实际局限与适用场景。引用真实文献，附录放对应代码和题目要求材料。
- 用连贯学术段落写正文，去掉内部文件路径、执行日志和为回应质疑而写的空话。需要润色时只取 `../paper-launch-polish/SKILL.md` 的表达建议，不改模板体例、证据、假设边界和数值。按赛制如实保留声明。

常规问直写必要的思路、推导、结果和校验，按模板保留完整章节。不要求每问声明创新。若有经验证的改进，把第二、三阶段验证过的关键发现放进原有问题分析、建模、求解和检验段落，写清常规处理的局限、改变的数学关系、证据与适用范围。摘要优先写能改变判断的定量结果或成立条件。不要另加“评委得分点”章节或把候选方法清单塞进正文。

### 步骤 5：参考文献

只用已核实且实际支持论据的文献，正文和文后条目逐一对应。沿用项目原有的引用机制及格式，以下仅为无既定格式时的语法示例。

**Typst 引擎**：

```typst
#set enum(numbering: "[1]")
#enum[
  作者. 题名[J]. 期刊名, 年份, 卷(期): 页码.
  Author. "Title." Journal or Conference, year.
]
```

正文上标引用：`相关研究已用于物流网络优化#super("[1]")。`

**LaTeX 引擎**：

```latex
\begin{thebibliography}{99}
  \bibitem{ref1} 作者. 题名[J]. 期刊名, 年份, 卷(期): 页码.
  \bibitem{ref2} Author. "Title." Journal, year.
\end{thebibliography}
```

正文引用用 `\cite{ref1}` 或 `\cite{ref1,ref2}`。

### 步骤 6：最后撰写摘要或总结

在所有章节完成后撰写中文摘要或英文 Summary Sheet。逐问写清方法与回答，定量结果从结果报告核对单位、场景和有效位数，定性任务给出明确结论。末段串联各问，不重复堆数字。按原模板处理关键词、摘要页与页数。

## LaTeX 写作要点

以下要点供 **LaTeX 引擎**使用。Typst 语法可参考已安装的 typst-author。以下片段只示意正文语法，不能替换模板导言区。

### 编译命令

从论文入口目录执行 `xelatex -interaction=nonstopmode -halt-on-error main.tex` 至少两次。若引用或目录未稳定则继续按项目工具链处理。Typst 在项目根目录使用 `typst compile --root . paper/main.typ paper/main.pdf`。核对输出和警告。

### 图表插入

```latex
\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.85\textwidth]{../figures/fig_q1.pdf}
  \caption{图注}
  \label{fig:q1}
\end{figure}

% 三线表
\begin{table}[htbp]
  \centering
  \caption{表注}
  \begin{tabular}{ccc}
    \toprule
    \textbf{列1} & \textbf{列2} & \textbf{列3} \\
    \midrule
    数据 & 数据 & 数据 \\
    \bottomrule
  \end{tabular}
\end{table}
```

### 交叉引用

```latex
如图~\ref{fig:q1}所示，...   % 图片引用
式~(\ref{eq:objective}) 给出...   % 公式引用
见第~\pageref{fig:q1} 页   % 页码引用
```

### 数学公式

```latex
行内公式：$f(x) = \sum_{i=1}^n \theta_i \phi_i(x)$

行间公式：
\begin{equation}
  \mathcal{L}(\theta) = \frac{1}{N}\sum_{i=1}^N (y_i - \hat{y}_i)^2
  \label{eq:objective}
\end{equation}
```

### 章节和强调

```latex
\section{问题重述}
\subsection{问题背景}
\textbf{问题一：} xxx   % 对应 Typst 的 #strong
```
