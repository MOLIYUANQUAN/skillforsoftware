---
name: dead-code
description: 死代码清理。先用工具（ruff、vulture、knip、coverage 等）找出没用到的代码，再逐条核实排除误报，小批量删除，每批跑一遍测试并单独提交。用户输入 /dead-code，或要求删掉没用的代码时使用。
argument-hint: "[范围，可留空]"
---

# 死代码清理

AI 靠眼睛扫代码，会漏，也会误判。所以先让工具找出候选，再由你逐条核实。

## 1. 用工具找候选

按项目语言选工具。没装的先作为开发依赖装上，并告诉用户。

- **Python**
  - `ruff check --select F401,F841 .`：没用到的 import 和变量
  - `vulture . --min-confidence 80`：没被调用的函数、类和属性
  - `coverage run -m pytest && coverage report -m`：测试从来没跑到的代码。只能作参考，不能单凭它就删
- **JavaScript / TypeScript**
  - `npx knip`：没用到的文件、导出和依赖
  - 编译选项 `noUnusedLocals`、`noUnusedParameters`
- **其他语言**：找这门语言常用的未使用代码检测工具。没有的话，就用编辑器或语言服务器的“查找引用”逐个确认。
- **依赖**：`package.json`、`pyproject.toml`、`requirements.txt` 里有没有从来没被 import 的包。

## 2. 逐条核实（最重要的一步）

工具会误报。下面这些情况**不能删**，或者删之前必须先问用户：

- 通过字符串、`getattr`、反射、`importlib` 动态调用的
- 用装饰器注册的，比如 Web 路由、CLI 命令、事件处理、插件
- 被配置文件、模板、脚本、Dockerfile 或 CI 引用的
- 对外公开的接口：库的公开 API，被其他仓库调用的函数
- 测试夹具（fixture）和数据库迁移文件
- 框架约定的入口，比如 `__init__`、`main`、生命周期函数

核实方法：在整个仓库里搜这个名字（非代码文件也要搜），看有没有调用方。确认零引用，才算死代码。

## 3. 小批量删除

- 每批只删一类东西或一个模块，不要一次全删。
- 每批删完，跑全部 lint、类型检查和测试。全部通过后单独提交，提交信息写明删了什么，凭什么确定它没用。
- 拿不准的放进“待确认”清单，交给用户决定。

## 4. 汇报，防复发

- 汇报删了多少行、多少文件，移除了哪些依赖，以及待确认清单。
- 把检测工具加进 lint、pre-commit 或 CI，让新的死代码一出现就报错（见 /lock-in）。
