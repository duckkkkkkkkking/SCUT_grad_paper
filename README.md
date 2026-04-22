# SCUT Graduation Paper

本仓库用于撰写毕业论文《详细布局后时序驱动的单元重定位与门尺寸优化及 GPU 加速实现》。

## 目录结构

```text
SCUT_grad_paper/
├── main.tex                    # 主入口文件
├── Makefile                    # 构建脚本
├── frontmatter/
│   ├── metadata.tex            # 论文元数据（题目、作者等）
│   └── titlepage.tex           # 封面
├── refs/
│   └── references.bib          # 参考文献数据库
├── scripts/
│   ├── inkscape                # SVG 转 PDF 包装脚本（使用 cairosvg）
│   └── *.py                    # 各章节 SVG 图片生成脚本
└── chapters/
    ├── ch01_introduction/      # 第1章 绪论
    ├── ch02_background/        # 第2章 相关基础与问题建模
    ├── ch03_method/            # 第3章 增量式协同优化方法
    ├── ch04_gpu_acceleration/  # 第4章 GPU 加速设计与实现
    └── ch05_experiments/       # 第5章 实验设计与结果分析
```

每个章节目录包含：

```text
chapters/chXX_*/
├── chapter.tex      # 章节正文
├── figures/         # 编译后的图片文件（.pdf / .svg）
└── figure_src/      # 图片源码（TikZ / Python 绘图脚本等）
```

## 环境依赖

### 必需软件

| 软件 | 用途 |
|------|------|
| XeLaTeX | LaTeX 编译引擎（支持 CJK 字体） |
| Biber | BibLaTeX 参考文献后端 |
| Inkscape ≥ 1.0 | SVG 转 PDF（`svg` 宏包后端，**必需**） |
| Python 3 + matplotlib | 生成数据图表（第5章） |

### 中文字体

论文使用 Noto CJK 字体，请确保系统已安装：

```bash
# Ubuntu / Debian
sudo apt install fonts-noto-cjk

# 或确认 fc-list 中存在：
fc-list :lang=zh | grep "Noto"
```

### Python 依赖（用于生成图表）

```bash
pip3 install matplotlib numpy
```

### Inkscape（SVG 渲染必需）

`svg` 宏包在编译时会调用系统 Inkscape 将 SVG 文件转为 PDF。请确保已安装：

```bash
# Ubuntu / Debian
sudo apt install inkscape

# 验证
inkscape --version   # 需要 ≥ 1.0
```

## 构建方式

### 推荐方式：从零干净编译

使用 `scripts/rebuild.sh` 脚本，该脚本会先删除所有编译产物，然后按正确顺序执行完整编译流程：

```bash
./scripts/rebuild.sh
```

该脚本执行以下步骤：
1. 清理所有 `.aux`、`.bcf`、`.bbl`、`.xdv`、`.pdf` 等中间文件
2. `xelatex -shell-escape` → 生成 `.bcf` 和交叉引用
3. `biber main` → 处理参考文献
4. `xelatex -shell-escape` → 引入参考文献和交叉引用
5. `xelatex -shell-escape` → 最终定稿

输出为 `main.pdf`。

### 增量编译（Makefile）

如果已有编译产物，只需增量更新：

```bash
make            # latexmk -xelatex -shell-escape main.tex
make clean      # 清理辅助文件
make distclean  # 清理所有生成文件（含 PDF）
```

> **注意**：`make` 依赖 `latexmk`，且不会自动清理旧的 `.xdv`。如果遇到"表面成功但内容未更新"的情况，请改用 `./scripts/rebuild.sh` 从零编译。

### 手动编译

```bash
xelatex -interaction=nonstopmode -shell-escape main.tex
biber main
xelatex -interaction=nonstopmode -shell-escape main.tex
xelatex -interaction=nonstopmode -shell-escape main.tex
```

> `-shell-escape` 是必需的，`svg` 宏包需要调用系统 Inkscape 将 SVG 转为 PDF。

### SVG 图片处理

本项目使用 `svg` 宏包加载 SVG 示意图：

- `main.tex` 中设置 `\usepackage[inkscapelatex=false]{svg}`
- `\svgsetup{inkscapeexe={inkscape}}` 指向系统 Inkscape
- 编译时 `svg` 宏包自动调用 Inkscape 将 SVG 转为 PDF 嵌入

如果遇到 SVG 编译错误，请确认 `inkscape --version` 可正常输出（需要 ≥ 1.0）。

## 写作约定

如果后续需要分章节扩写，请继续沿用以下约定：

- 每一章使用独立目录，命名格式为 `ch{NN}_{name}/`。
- 章节正文放在 `chapter.tex`，通过 `\include{chapters/ch{NN}_{name}/chapter}` 引入 `main.tex`。
- 静态图片放在对应章节的 `figures/`。
- TikZ 或绘图源码放在对应章节的 `figure_src/`。
- 数据型图表使用 Python + matplotlib 绘制，保存为 PDF 格式。
- 示意图使用 SVG 格式。
- 参考文献统一维护在 `refs/references.bib`，使用 BibLaTeX + Biber 处理。
