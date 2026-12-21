# AGENTS.md

本项目是中文自编数学讲义《算术张量几何》（面向已学过线性代数与微积分的读者），以 `references/Arithmetic-tensor-geometry-December-11-2026/` 中的 OpenAI 预印本为底本，使用 XeLaTeX（`ctexbook` + Fandol 字体 + TikZ）排版。

## 目录结构

- `main.tex`：全书总入口，按序引入封面、目录、六篇正文与书后内容。
- `style.tex`：页面尺寸、配色、页眉页脚、数学符号、定理环境、习题与 TikZ 样式定义。
- `front/cover.tex`：TikZ 封面。
- `parts/`：正文六篇目录：
  - `01-geometry/`：第一篇（已完成四章 `01-shared.tex`–`04-width.tex`）。
  - `02-spectrum/`、`03-arithmetic/`、`04-proofs/`、`05-number-fields/`、`06-applications/`：后五篇占位目录，当前 `part.tex` 均为注释状态。
- `back/solutions.tex`：各章习题参考解答。
- `back/reading.tex`：与原论文的章节、页码对读表及说明。
- `references/`：**只读底本目录**（含原论文 `paper.pdf` 与 `build/main.tex`），不要修改。
- `output/`：已纳入 Git 跟踪的成品目录（`output/pdf/arithmetic-tensor-geometry.pdf`、`output/preview.png`）。
- `tmp/`：编译中间文件与临时产物目录（已在 `.gitignore` 中）。

## 编译与验证

在项目根目录（Windows PowerShell）执行：

```powershell
.\build.ps1
```

脚本会用 XeLaTeX 自动编译 2–4 遍直至交叉引用收敛，将成品输出到 `output/pdf/arithmetic-tensor-geometry.pdf`，日志位于 `tmp/pdfs/main.log`。修改 `.tex` 后应运行该脚本，确认无报错、无未解析引用，并留意 `Overfull`、`Missing character` 与 `LaTeX Warning` 提示。不要把 `.aux`/`.log` 等中间文件留在仓库根目录。

## 写作与体例约定

- **启用后续篇目**：续写后五篇时，在对应 `parts/0X-*/part.tex` 取消注释 `\bookpart{...}` 并按顺序 `\input` 章节文件；阶段性扩充范围时同步更新 `README.md`、`front/cover.tex` 及 `style.tex` 中的 `pdftitle`/`pdfsubject`。
- **样式复用**：沿用 `style.tex` 已有配色（`ink`/`sea`/`rust`/`mist`/`slate`）、环境（`defn`/`prop`/`thm`/`exmp`/`tasks`）、宏（`\key`、`\lead`、`\figtext`、`\problems`、`\bookpart`）及 TikZ 样式（`pt`/`wire`/`axis`/`cutline`）。
- **习题与对读**：每章末尾使用 `\problems` 与 `tasks` 环境列习题，并在 `back/solutions.tex` 同步补充解答；讲义使用独立章节与命题编号，与原论文的页码/节号对照维护在 `back/reading.tex`。
- **记号一致**：默认有限维复向量空间，`\log` 表示 $\log_2$，延续已有记号（如 `D_I(d)`、`\Delta(I)`、`\preceq`、`\cut`、`r_\cut`）；新增跨章符号优先在 `style.tex` 统一定义。

## 多 Harness 同步约定

- **以 Git 为准**：开始任务前先检查 `git status`（有远端更新先同步）；若工作区存在未提交改动，先读 `git diff` 再继续，避免覆盖另一 harness 的进展。
- **避免并发改同一工作区**：默认交替编辑并在完成一个逻辑阶段后编译提交；若需同时运行两个 harness，使用独立分支或 `git worktree` 隔离。
- **处理共享与二进制文件**：修改 `main.tex`、`style.tex`、`back/*.tex` 时注意合并；`output/pdf/arithmetic-tensor-geometry.pdf` 为二进制成品，不手动合并 PDF，合并源码后重跑 `.\build.ps1` 重新生成即可。
- **不提交私有/临时状态**：各 harness 的私有配置、草稿或临时脚本不要入库，临时文件统一放 `tmp/`。
