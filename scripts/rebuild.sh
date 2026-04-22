#!/usr/bin/env bash
set -euo pipefail

# rebuild.sh — 清理所有编译产物并从零重新编译论文
# 用法: ./scripts/rebuild.sh

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
MAIN="main.tex"

cd "$PROJECT_ROOT"

echo "=== 清理编译产物 ==="
# 清理 latexmk 管理的辅助文件
latexmk -c "$MAIN" 2>/dev/null || true
# 清理 latexmk 可能未覆盖的文件
rm -f main.bcf main.bbl main.run.xml main.blg
rm -f main.fdb_latexmk main.fls
rm -f main.xdv main.pdf
rm -f main.out main.toc main.log main.aux
# 清理各章节的 .aux
find chapters -name "chapter.aux" -delete 2>/dev/null || true

echo ""
echo "=== 第1步: XeLaTeX（生成 .bcf 和交叉引用） ==="
xelatex -interaction=nonstopmode -shell-escape "$MAIN"

echo ""
echo "=== 第2步: Biber（处理参考文献） ==="
biber main

echo ""
echo "=== 第3步: XeLaTeX（引入参考文献和交叉引用） ==="
xelatex -interaction=nonstopmode -shell-escape "$MAIN"

echo ""
echo "=== 第4步: XeLaTeX（最终定稿） ==="
xelatex -interaction=nonstopmode -shell-escape "$MAIN"

echo ""
echo "=== 编译完成 ==="
if [[ -f main.pdf ]]; then
  PAGES=$(grep -c '/Type /Page[^s]' main.pdf 2>/dev/null || echo "?")
  SIZE=$(du -h main.pdf | cut -f1)
  echo "输出: main.pdf ($PAGES 页, $SIZE)"
else
  echo "错误: main.pdf 未生成，请检查 main.log"
  exit 1
fi
