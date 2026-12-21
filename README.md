# 算术张量几何

[打开第一、二篇合订试读稿](output/pdf/arithmetic-tensor-geometry.pdf) · [版面预览](output/preview.png) · [原论文](references/Arithmetic-tensor-geometry-December-11-2026/paper.pdf) · [原论文源码](references/Arithmetic-tensor-geometry-December-11-2026/build/main.tex)

本项目是中文自编讲义，面向已学过线性代数与微积分的读者。第一篇从共享指标的具体构造出发，证明精确限制下的几何成本下界。第二篇从割秩积分的直和反例出发，引入渐近谱，证明三角形张量的渐近次秩公式和精确分解的成本下界。原论文的严格谱比较与平面谱泛函存在性定理作为引用结果使用。书后有习题解答和原文页码对照。

## 编译

使用 TeX Live 的 XeLaTeX、ctexbook、Fandol 字体和 TikZ。Windows 下在项目根目录运行

```powershell
.\build.ps1
```

脚本至少编译两遍，检查交叉引用，并将成品写到 `output/pdf/arithmetic-tensor-geometry.pdf`。中间文件保存在 `tmp/pdfs/`。也可在编辑器中选择根目录的 `main.tex`，用 XeLaTeX 连续编译两遍，成品默认在根目录。

## 结构与进度

| 篇目 | 目录 | 内容 |
| --- | --- | --- |
| 第一篇　张量的几何 | [01-geometry](parts/01-geometry/part.tex) | 已写四章。共享指标、局部线性变换、割秩、投影和平均宽度 |
| 第二篇　张量的渐近谱 | [02-spectrum](parts/02-spectrum/part.tex) | 已写第五至八章。张量半环与谱点、渐近限制与谱比较、三角形张量的渐近次秩、谱泛函与欧氏距离 |
| 第三篇　算术张量几何 | [03-arithmetic](parts/03-arithmetic/part.tex) | 拟讲范数误差、整除误差与模比较 |
| 第四篇　核心证明 | [04-proofs](parts/04-proofs/part.tex) | 拟讲欧氏平坦空间、网络压缩与递归构造 |
| 第五篇　数论中的张量 | [05-number-fields](parts/05-number-fields/part.tex) | 拟讲数域、赋值、域迹与阿代尔比较 |
| 第六篇　理论应用 | [06-applications](parts/06-applications/part.tex) | 拟讲丢番图逼近、超越数论与相关研究 |

全书入口为 [main.tex](main.tex)，共用样式见 [style.tex](style.tex)。后四篇仅预留文件，暂不显示在目录中。续写时在对应的 `part.tex` 启用 `\bookpart` 并用 `\input` 引入各章。习题放在对应章节，解答集中在 [back/solutions.tex](back/solutions.tex)。

## 原文版本

底本为 [OpenAI 的公开预印本](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026)，仓库标注 2026 年 12 月 11 日版，论文扉页为 12 月 9 日。项目保留下载时的 PDF、LaTeX 源码和原版说明。原稿独立于讲义编译。

- PDF SHA-256 `532B755B3DA3966C6BCCA40D8FC0ECBACE19C87170C0EE0EB41456185F763A68`
- 源码 SHA-256 `E2535996D9B9D318FD527F56FFF8E0480A20027220C37A196BC02F98A44DEE23`
