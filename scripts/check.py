#!/usr/bin/env python3
"""检查 skills/ 下每个 SKILL.md 的格式，以及 README 表格是否和 skill 列表一致。

用法：python3 scripts/check.py
有错误时以非零状态退出，可以放进 pre-commit 或 CI。
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
README = ROOT / "README.md"

ALLOWED_KEYS = {"name", "description", "argument-hint", "disable-model-invocation"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
# /名字 形式的引用；前面紧挨着字母、数字、点、斜杠、波浪线的不算（排除路径）
REF_RE = re.compile(r"(?<![A-Za-z0-9_./~-])/([a-z][a-z0-9-]*)")
MAX_DESCRIPTION = 1024


def parse_frontmatter(text):
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, None, "第一行必须是 ---"
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, None, "frontmatter 没有结束的 ---"
    fields = {}
    for raw in lines[1:end]:
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if ":" not in line:
            return None, None, f"frontmatter 这一行看不懂：{raw}"
        key, value = line.split(":", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        fields[key.strip()] = value
    body = "\n".join(lines[end + 1:])
    return fields, body, None


def main():
    errors = []
    skills = {}

    if not SKILLS_DIR.is_dir():
        print("找不到 skills/ 目录")
        return 1

    for folder in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        path = folder / "SKILL.md"
        rel = path.relative_to(ROOT)
        if not path.is_file():
            errors.append(f"{folder.relative_to(ROOT)}：缺少 SKILL.md")
            continue
        fields, body, err = parse_frontmatter(path.read_text(encoding="utf-8"))
        if err:
            errors.append(f"{rel}：{err}")
            continue

        for key in fields:
            if key not in ALLOWED_KEYS:
                errors.append(f"{rel}：不支持的字段 {key}（只用 {', '.join(sorted(ALLOWED_KEYS))}）")

        name = fields.get("name", "")
        if name != folder.name:
            errors.append(f"{rel}：name 是 “{name}”，必须和文件夹名 “{folder.name}” 一致")
        if not NAME_RE.match(folder.name) or folder.name.lower() == "synced":
            errors.append(f"{rel}：文件夹名只能用小写字母、数字和连字符（且不能叫 synced）")

        desc = fields.get("description", "")
        if not desc:
            errors.append(f"{rel}：缺少 description")
        elif len(desc) > MAX_DESCRIPTION:
            errors.append(f"{rel}：description 有 {len(desc)} 个字符，超过 {MAX_DESCRIPTION}")

        dmi = fields.get("disable-model-invocation")
        if dmi is not None and dmi not in ("true", "false"):
            errors.append(f"{rel}：disable-model-invocation 只能是 true 或 false")

        if not body.strip():
            errors.append(f"{rel}：正文是空的")

        skills[folder.name] = (rel, desc + "\n" + body)

    # skill 之间的 /名字 引用必须指向存在的 skill
    for name, (rel, text) in skills.items():
        for ref in sorted(set(REF_RE.findall(text))):
            if ref not in skills:
                errors.append(f"{rel}：引用了不存在的 skill /{ref}")

    # README 表格要和 skill 列表一致
    if README.is_file():
        readme = README.read_text(encoding="utf-8")
        listed = set(re.findall(r"^\|\s*`/([a-z0-9-]+)`", readme, flags=re.M))
        for name in skills:
            if name not in listed:
                errors.append(f"README.md：表格里缺少 /{name}")
        for name in sorted(listed - set(skills)):
            errors.append(f"README.md：表格里的 /{name} 不存在对应的 skill")
    else:
        errors.append("缺少 README.md")

    if errors:
        print(f"发现 {len(errors)} 个问题：")
        for e in errors:
            print(f"  - {e}")
        return 1
    print(f"检查通过：{len(skills)} 个 skill")
    return 0


if __name__ == "__main__":
    sys.exit(main())
