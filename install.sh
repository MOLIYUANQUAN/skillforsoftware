#!/usr/bin/env bash
# 把 skills/ 下的每个 skill 软链接到目标目录（默认 ~/.claude/skills）。
# 因为是软链接，之后 git pull 就能拿到更新；新增或改名 skill 后重新运行一次即可。
#
# 用法：
#   ./install.sh                              装到 ~/.claude/skills（所有项目可用）
#   ./install.sh 项目路径/.claude/skills       只装到某个项目
#   ./install.sh --uninstall [目标目录]        移除本仓库创建的链接
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$REPO_DIR/skills"

mode=install
if [[ "${1:-}" == "--uninstall" ]]; then
  mode=uninstall
  shift
fi
TARGET="${1:-$HOME/.claude/skills}"

if [[ $mode == uninstall ]]; then
  [[ -d "$TARGET" ]] || { echo "目标目录不存在：$TARGET"; exit 0; }
  for link in "$TARGET"/*; do
    [[ -L "$link" ]] || continue
    case "$(readlink "$link")" in
      "$SRC"/*) rm "$link"; echo "已移除：$(basename "$link")" ;;
    esac
  done
  exit 0
fi

mkdir -p "$TARGET"

# 清理指向本仓库、但对应 skill 已被删除或改名的旧链接
for link in "$TARGET"/*; do
  [[ -L "$link" ]] || continue
  dest="$(readlink "$link")"
  case "$dest" in
    "$SRC"/*) [[ -e "$dest" ]] || { rm "$link"; echo "已清理失效链接：$(basename "$link")"; } ;;
  esac
done

installed=0
skipped=0
for dir in "$SRC"/*/; do
  src="${dir%/}"
  name="$(basename "$src")"
  link="$TARGET/$name"

  if [[ -L "$link" ]]; then
    if [[ "$(readlink "$link")" == "$src" ]]; then
      continue
    fi
    echo "跳过：$name（已有同名链接指向 $(readlink "$link")，不覆盖）"
    skipped=$((skipped + 1))
    continue
  elif [[ -e "$link" ]]; then
    echo "跳过：$name（目标目录里已有同名文件夹，不覆盖）"
    skipped=$((skipped + 1))
    continue
  fi

  ln -s "$src" "$link"
  echo "已安装：$name"
  installed=$((installed + 1))
done

echo "完成：新装 $installed 个，跳过 $skipped 个。目标目录：$TARGET"
