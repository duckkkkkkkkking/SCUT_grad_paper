# SCUT Graduation Paper

本仓库用于撰写毕业论文《详细布局后时序驱动的单元重定位与门尺寸优化及 GPU 加速实现》。

## 目录结构

```text
SCUT_grad_paper/
├── main.tex
├── frontmatter/
│   ├── metadata.tex
│   └── titlepage.tex
├── refs/
│   └── references.bib
└── chapters/
    └── ch01_introduction/
        ├── chapter.tex
        ├── figures/
        └── figure_src/
```

## 构建方式

推荐使用 `xelatex + biber + xelatex + xelatex`，并开启 `-shell-escape` 以支持 `svg` 图片导出。

如果本机装有 `latexmk`，可直接运行：

```bash
latexmk -xelatex -shell-escape main.tex
```

如果后续需要分章节扩写，请继续沿用以下约定：

- 每一章使用独立目录。
- 章节正文放在 `chapter.tex`。
- 静态图片放在对应章节的 `figures/`。
- TikZ 或绘图源码放在对应章节的 `figure_src/`。
- 参考文献统一维护在 `refs/references.bib`。
