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
| latexmk | 自动化 LaTeX 构建工具 |
| Python 3 + matplotlib | 生成数据图表（第5章） |
| cairosvg | 将 SVG 转换为 PDF（svg 宏包后端） |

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
# cairosvg 可通过系统包管理器安装：
sudo apt install python3-cairosvg   # Ubuntu / Debian
# 或 pip 安装：
pip3 install cairosvg
```

## 构建方式

### 推荐方式：使用 Makefile

```bash
# 完整编译（xelatex + biber + xelatex × 2）
make

# 清理辅助文件
make clean

# 清理所有生成文件（含 PDF）
make distclean
```

### 手动编译

如果未安装 `latexmk`，可按以下步骤手动编译：

```bash
# 第1步：XeLaTeX 生成 .bcf 和交叉引用信息
xelatex -interaction=nonstopmode -shell-escape main.tex

# 第2步：Biber 处理参考文献
biber main

# 第3步：XeLaTeX 引入参考文献并解析交叉引用
xelatex -interaction=nonstopmode -shell-escape main.tex

# 第4步：XeLaTeX 最终定稿（确保所有引用正确）
xelatex -interaction=nonstopmode -shell-escape main.tex
```

> **注意**：`-shell-escape` 是必需的，因为 `svg` 宏包需要在编译时调用外部脚本（`scripts/inkscape`）将 SVG 文件转换为 PDF。

### SVG 图片处理

本项目使用 `svg` 宏包加载 SVG 图片，配置如下：

- `main.tex` 中设置 `\usepackage[inkscapelatex=false]{svg}`
- `\svgsetup{inkscapeexe={./scripts/inkscape}}` 指向自定义包装脚本
- `scripts/inkscape` 使用 `cairosvg` 将 SVG 转为 PDF（无需安装 Inkscape）

如果遇到 SVG 编译错误，请确认：
1. `cairosvg` 已安装且可通过命令行调用
2. `scripts/inkscape` 具有可执行权限：`chmod +x scripts/inkscape`

## 写作约定

如果后续需要分章节扩写，请继续沿用以下约定：

- 每一章使用独立目录，命名格式为 `ch{NN}_{name}/`。
- 章节正文放在 `chapter.tex`，通过 `\include{chapters/ch{NN}_{name}/chapter}` 引入 `main.tex`。
- 静态图片放在对应章节的 `figures/`。
- TikZ 或绘图源码放在对应章节的 `figure_src/`。
- 数据型图表使用 Python + matplotlib 绘制，保存为 PDF 格式。
- 示意图使用 SVG 格式。
- 参考文献统一维护在 `refs/references.bib`，使用 BibLaTeX + Biber 处理。
