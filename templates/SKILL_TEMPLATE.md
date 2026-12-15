---
name: my-skill
description: 一句话写清“做什么 + 什么时候用”，包括用户可能说的话。AI 靠这一段决定什么时候调用，不超过 1024 个字符。
argument-hint: "[可选：命令后面跟什么参数]"
disable-model-invocation: true
---

# 标题

一两句话：为什么需要这个 skill，它解决什么问题。

## 步骤

1. ……
2. ……

## 输出格式（可选）

```
……
```

## 禁止（可选）

- ……

<!--
填写说明（复制后删掉这段）：
- 把 name 改成文件夹名，只用小写字母、数字和连字符。
- disable-model-invocation: true 表示只能手动输入 /名字 调用。
  想让 AI 在合适时自动调用，就删掉这一行。
- argument-hint 只是输入时的提示，不需要可以删掉。
- 引用其他 skill 时写 /名字，scripts/check.py 会检查被引用的 skill 是否存在。
-->
