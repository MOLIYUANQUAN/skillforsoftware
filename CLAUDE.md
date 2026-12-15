# 这个仓库

个人 skill 库：每个 skill 是 `skills/<名字>/SKILL.md`，一个文件夹一个 skill。内容用中文写。

## 修改规则

- 新 skill 从 `templates/SKILL_TEMPLATE.md` 复制，删掉末尾的填写说明。
- 文件夹名必须和 frontmatter 里的 `name` 一致，只用小写字母、数字和连字符。
- `description` 写清“做什么 + 什么时候用”，不超过 1024 个字符。
- frontmatter 只用 `name`、`description`、`argument-hint`、`disable-model-invocation` 这四个字段。
- skill 之间用 `/名字` 互相引用，被引用的 skill 必须存在。
- 新增、改名或删除 skill 时，同步更新 `README.md` 里的表格。
- 改完运行 `python3 scripts/check.py`，通过才算完成。
- 写 skill 时保持简短：步骤清楚、可执行，不写空话。
