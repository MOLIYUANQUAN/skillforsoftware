# skillforsoftware

用 AI agent（Claude Code 等）做软件开发的个人 skill 库。

思路来自 Lauren Tan（土豆姐）、Boris Cherny、Matt Pocock 等人的公开分享，一句话概括：**提示词负责对齐意图，测试、类型、lint 这类自动检查负责守住质量。**

## 安装

```bash
git clone https://github.com/MOLIYUANQUAN/skillforsoftware.git ~/skillforsoftware
cd ~/skillforsoftware
./install.sh
```

装好后，在 Claude Code 里输入 `/` 就能看到这些命令。

- **更新**：`git pull` 就行。安装用的是软链接，改动会自动生效。新增或改名了 skill，再跑一次 `./install.sh`。
- **只装到某个项目**：`./install.sh 项目路径/.claude/skills`
- **卸载**：`./install.sh --uninstall`
- **其他工具**（Cursor、Codex 等）：把目标目录换成它们读取 skills 的目录，例如 `./install.sh ~/.cursor/skills`
- **上传到 claude.ai**：先删掉 frontmatter 里的 `argument-hint` 和 `disable-model-invocation` 两行，claude.ai 不认这两个字段。

## Skill 一览

“自动”一列：**是** 表示 AI 判断合适时会自己调用；**否** 表示只能你手动输入命令调用。

### 对齐：动手之前

| 命令 | 作用 | 自动 |
|---|---|---|
| `/restate` | 复述目标、问题、隐含前提和完成标准，等你确认 | 否 |
| `/grill` | 反向采访，一次问一个问题并附推荐答案，直到双方对齐 | 否 |
| `/reframe` | 教你这个领域的术语，再用术语重写你的需求 | 否 |
| `/plain` | 把上一条回复用大白话重说一遍 | 是 |
| `/catch-up` | 切回窗口时，只汇报做决定需要的信息 | 是 |

### 执行：做事的方式

| 命令 | 作用 | 自动 |
|---|---|---|
| `/moonshot` | 夸张目标（快 100 倍、代码砍一半），逼出结构性方案 | 否 |
| `/root-cause` | 修 bug 先复现、再找根因、在根因处修，不打补丁 | 是 |
| `/prove-it` | 说“完成”之前必须拿出测试、截图、前后对比等证据 | 是 |
| `/lock-in` | 被纠正后，把错误变成 lint、类型或测试，而不是加文字规则 | 是 |
| `/tidy` | 功能做完后，清理这次改动引入的多余代码 | 是 |

### 代码大扫除

| 命令 | 作用 | 自动 |
|---|---|---|
| `/cleanup` | 总流程：安全网 → 体检 → 死代码 → 注释和补丁 → 结构简化 → 锁住成果，每步都有可直接复制的提示词 | 否 |
| `/safety-net` | 重构之前先补现状测试，把当前行为固定下来 | 是 |
| `/debt-audit` | 只读体检：用 git 历史找热点，输出技术债清单 | 是 |
| `/dead-code` | 工具找候选，逐条核实，小批量删除 | 是 |
| `/clean-comments` | 删掉过时和误导性注释，修掉临时补丁的根因 | 是 |

## 推荐用法

1. 用语音把想法一口气说出来，然后 `/restate`
2. 需求还模糊就 `/grill`，描述不清就 `/reframe`
3. 在 plan mode 里定计划：只给目标，不给步骤
4. 做完后 `/tidy`，再 `/prove-it`
5. AI 犯错被你纠正后，`/lock-in`
6. 定期跑一次 `/cleanup`

想让 `/plain`、`/root-cause` 这些自动生效，可以把 `templates/CLAUDE.template.md` 复制到项目里，改名为 `CLAUDE.md` 再按项目修改。

## 新增或修改 skill

1. 把 `templates/SKILL_TEMPLATE.md` 复制成 `skills/<名字>/SKILL.md`
2. 文件夹名要和 frontmatter 里的 `name` 一致，只用小写字母、数字和连字符
3. 在本 README 的表格里加一行
4. 运行 `python3 scripts/check.py`，通过后再提交

可选：运行 `git config core.hooksPath .githooks`，之后每次 commit 都会自动跑检查。

用 Claude Code 改这个仓库时，它会读取根目录的 `CLAUDE.md`，自动遵守上面这些规则。

## 参考

- [Claude Code 官方最佳实践](https://code.claude.com/docs/en/best-practices)
- [Matt Pocock 的 skills（grill-me 等）](https://github.com/mattpocock/skills)
- [量子位：土豆姐 AI Engineer 演讲报道](https://www.qbitai.com/2026/11/511830.html)
- [人人都是产品经理：土豆姐提示词解析](https://www.woshipm.com/ai/6507272.html)

本仓库的 skill 内容是根据这些分享的思路重新写的，不是原文。
