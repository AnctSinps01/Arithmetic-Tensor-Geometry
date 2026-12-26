# STATE.md

本文件记录《算术张量几何》讲义的当前进度、各篇审校深度、高发风险清单与跨对话交接状态。永久写作规范、文风要求与编译命令见 [AGENTS.md](AGENTS.md)。

## 当前快照

- **Git 状态**：分支 `main`，全书六篇均已完成多轮审校与全书通读终检（历史基线 `46cda8a`，最新提交见 `git log -n 1 --oneline`），当前工作区以 `git status` 为准。
- **成品 PDF**：`output/pdf/arithmetic-tensor-geometry.pdf`，共 **168 页**（含六张篇扉页和封底）。
- **装帧**：「星野度量」已用于封面、封底、目录、六篇扉页、正文和习题解答。底图及生成脚本见 `art/`，重绘方法见 README。
- **编译日志**：`tmp/pdfs/main.log` 零报错、零 `LaTeX Warning`、零 `hyperref Warning`、零 `Overfull \hbox`、零 `Missing character`。
- **只读底本**：`references/Arithmetic-tensor-geometry-December-11-2026/`（含 `paper.pdf` 与 `build/main.tex`），切勿修改。

## 全书六篇进度与审校深度

| 篇目与路径 | 相关提交 | 当前状态与审校深度 |
| --- | --- | --- |
| 第一篇 `parts/01-geometry/`（第 1–4 章） | `3ecdddd` / `54a6a5e` / `46cda8a` | 已重写；已完成两轮规范审校修订及全书通读终检（含 `back/solutions.tex`、`back/reading.tex`）。 |
| 第二篇 `parts/02-spectrum/`（第 5–8 章） | `a787e2d` / `54a6a5e` / `46cda8a` | 已重写；已完成两轮规范审校修订及全书通读终检（含 `back/solutions.tex`、`back/reading.tex`）。 |
| 第三篇 `parts/03-arithmetic/`（第 9–12 章） | `b599597` | 已重写；已完成两轮审校及全书通读终检（含 `back/solutions-03.tex`、`back/reading-later.tex`）。 |
| 第四篇 `parts/04-proofs/`（第 13–16 章） | `7a04afe` / 全书终检提交 | 已重写并打磨两轮；全书通读已消解第 14 章原论文定理编号歧义、第 15 章同段符号 `M` 撞车并校准 `back/reading-later.tex` 页码。 |
| 第五篇 `parts/05-number-fields/`（第 17–20 章） | `7842470` / `46cda8a` / 全书终检提交 | 已重写并完成两轮审校与逐页视觉检查；全书通读已理顺 `back/solutions-05.tex` 解答 18.2 对数恒等式并校准 `back/reading-later.tex` 页码。 |
| 第六篇 `parts/06-applications/`（第 21–24 章） | `7842470` | 已重写；已完成两轮独立盲审修订及全书通读终检（含 `back/solutions-06.tex`、`back/reading-later.tex`），已收敛无核心数学错误。 |

## 审校高发风险清单

后续复审（尤其是盲审或全书终检）请重点排查以下 6 类问题：

1. **中文长句的数学断句歧义**：例如把“某集合取值总数的素因子多项式有界”写成易被误读为“取值总数本身多项式有界”。
2. **调用前文定理时的边缘参数对齐**：例如允许 $0<a<1$ 时的常数放大、$P\ge 1$ 或充分大 $J$ 的起点、常数对参数的一致独立性说明。
3. **跨章回顾与总结句的概念走样**：避免在后章小结或导言中误述前章的反例机制或定义口径。
4. **习题与参考解答的笔误及边界遗漏**：检查等号/不等号笔误，以及 $k=0$、空集、$J\ge 2$、$0\log 0=0$ 等边界条件。
5. **对读表页码偏差**：对照 `references/Arithmetic-tensor-geometry-December-11-2026/paper.pdf` 实际印刷页码，留意 `back/reading.tex` 与 `back/reading-later.tex` 是否出现 1 页偏差或缺失范围。
6. **跨章符号撞车与孤立分页**：注意 `q`（惯用于 $2^q$）、`s`（如第 23 章用于 $J^\varepsilon$）等符号的跨章观感；章末孤立习题分页优先通过顺畅收紧措辞或公式排布收回，避免手插 `\clearpage`。

## 下一阶段可选方向（按优先级）

1. **作者人工抽查与定稿发布**：全书六篇（共 24 章、49 道习题及参考解答、两份原论文对读表与 168 页成品 PDF）均已完成多轮审校与全书跨篇通读终检；作者通读抽查关键重头章节（如第 14–16、23–24 章）确认满意后即可定稿发布。
2. **局部拓展或配套微调（可选）**：如后续拟微调个别章末习题留白，可在不破坏现有分页平衡的前提下按需处理。

## 跨对话与多 Harness 维护约定

- **新对话启动**：先读 `AGENTS.md` 与本文件，再执行 `git status` 与 `git log -n 5 --oneline`，确认是否有其他 harness 的新提交或未提交改动。
- **状态同步**：每完成一个逻辑阶段的修订、运行 `.\build.ps1` 验证并提交时，同步更新本文件中的进度表、PDF 页数与最新提交哈希。
