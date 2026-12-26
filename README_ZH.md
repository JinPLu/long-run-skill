# Long Run Skill · 无人值守长跑委托技能

[English](README.md) | **简体中文**

[![版本](https://img.shields.io/badge/版本-v0.6.0-111827)](CHANGELOG_ZH.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![零依赖](https://img.shields.io/badge/依赖-零第三方依赖-16A34A)](#快速开始)
[![支持平台](https://img.shields.io/badge/支持平台-Codex%20%C2%B7%20Claude%20Code%20%C2%B7%20Antigravity-2563EB)](#快速开始)

**把 8–24 小时的过夜编程与科研任务放心交给 AI Agent——不用写几百行施工单，也不怕白烧算力或睡醒看到跑偏的结果。**

让 Agent 过夜干活，最怕踩进两个极端：只给一句模糊愿望，模型容易跑偏十几小时；写满死板步骤清单，又会把强模型绑成只会逐项打卡的执行器，既不敢推翻错前提，也看不到更好的解法。**Long Run（`long-run`）** 是一个零依赖的轻量 Agent 技能，支持 **Codex**、**Claude Code** 与 **Antigravity**：开跑前先帮你一次对齐目标和算力，再生成精炼、高自由度的过夜委托书和一屏晨间验收地图。

## 它能帮你解决什么？

- **开跑前先对齐目标与算力账本：** 用大白话理清“跑完手里要拿到什么”，并把真实卡池容量与预计耗时并排摆清，避免白烧整晚算力或被莫名其妙的小上限卡住。
- **给足自由度，不把强模型绑死：** 用简短的终态目标和少数真红线替代冗长清单，让模型敢于质疑旧设想，凭实验数据自己走出更优路线。
- **中断后接着做。** 每个运行有自己的 `TASK.md`。恢复时先看顶部 600 字以内的摘要，核对代码、进程和产物版本，只重跑确实需要的检查。
- **少在准备环节白丢一晚：** 按你用的平台列出离开前要确认的事，例如权限、电脑不休眠、作业结束能唤醒 Agent，并指出哪些红线该用机制拦住，而不是只写在委托书里。
- **按任务选择协作方式。** 方向开放时各自提案、互评后由你决定。盲审逐条核对主张和原始证据。代码委托使用独立 worktree 和验收测试。
- **睡醒几秒验收的一屏 ASCII 地图：** 进展、关键结论、资源消耗和待你拍板的事项浓缩在一张纯文本视图里，明早打开一眼看全。

## 快速开始

克隆仓库并一键安装到本机已检测到的 Agent 平台（支持 `Claude Code`、`Codex`、`Cursor`、`Antigravity`、`GitHub Copilot`、`Gemini CLI`、`OpenCode`、`Hermes`、`Kiro`）：

```sh
git clone https://github.com/JinPLu/long-run-skill.git
python3 long-run-skill/scripts/install_skills.py
```

<details>
<summary>更多安装方式（预览安装目录、自动同步软链接、指定目录或无 Python 直接复制）</summary>

```sh
# 预览本机检测到的技能目录
python3 long-run-skill/scripts/install_skills.py --list

# 软链接模式（git pull 后自动同步最新版本）
python3 long-run-skill/scripts/install_skills.py --link

# 安装到自定义目录（或无需 Python 直接复制）
python3 long-run-skill/scripts/install_skills.py --dest /path/to/skills
cp -R long-run-skill/skills/long-run /path/to/skills/
```

</details>

准备起草或复盘长任务时直接调用即可（Claude Code / Antigravity / Cursor 中用 `/long-run`；Codex 中用 `$long-run`）：

```text
# 方向已定，安排过夜推进
/long-run 帮我起草今晚 16 小时 Codex 长跑委托书，提升 9B 代码修复模型在 SWE-bench Verified 上的通过率与单价

# 方向未定，做一轮开放式探索定题
/long-run 帮我起草一个 6 小时探索型长跑，结合仓内 research_notes/ 验证两条候选思路并敲定方向

# 跑完复盘，定位跑偏原因
/long-run 复盘昨晚的进度文件，帮我判断问题出在委托书、项目文档还是执行本身
```

交接时把冻结委托和看板留在 `TASK.md`，用 [预检脚本](skills/long-run/scripts/check_goal.py) 检查任务单与不超过 800 字符的启动口令。按 [宿主说明](skills/long-run/references/hosts.md) 确认目标已激活，才算交接完成。

## 效果预览

第 1 步只读不改文件：用大白话列清跑完拿到什么、预览明早验收用的一屏 ASCII 地图，并把卡池容量与预计消耗并排摆出，你回复一次就能拍板开跑。

![Long Run 对齐与一屏 ASCII 验收地图示例](assets/long-run-demo-zh.png)

## 内置场景支持

| 内置指南 | 适用场景 |
| --- | --- |
| [主工作流](skills/long-run/SKILL.md) | 开跑前目标与算力对齐、精炼过夜委托书、晨间一屏 ASCII 验收地图与跑后复盘。 |
| [科研型长跑](skills/long-run/references/research-runs.md) | 要得出实验结论的长跑：公平基线、可信的正负结果、留出数据隔离，以及方向未定时的 4–8 小时探索定题。 |
| [多平台启动参考](skills/long-run/references/hosts.md) | 离开前要做的事、启动命令，以及 Codex、Claude Code、Antigravity 上会让过夜任务中断的限制。 |
| [跨模型互审与协作](skills/long-run/references/cross-review.md) | 让 Claude Code、Codex、Antigravity 互相做独立复核，或把子任务隔离委派给另一个模型安全执行。 |

## 配套推荐

与 [**Clear-Eyed Skills**](https://github.com/JinPLu/clear-eyed-skills) 以及 [**Mainline Skill**](https://github.com/JinPLu/mainline-skill) 天然配套，组成完整的科研与工程推进闭环：
`clear-eyed-reading`（祛魅读外部论文）→ `clear-eyed-deep-review`（审视自有项目）→ `mainline`（和你一起敲定主线，并写进一个文件）→ **`long-run`**（把定好的方向或探索任务干净地委托给 Agent 过夜执行）。

每个都能单独使用。如果项目里有主线文件，Long Run 会从中取任务目的、贡献、它们靠哪些判断撑着，以及已否决的方向。科研长跑里最要紧的判断倒了时，Agent 会在你批准的预算内重新想、再验一个更好的想法，并以提议的形式交给你。

## 更多信息

查看 [设计依据](docs/design.md)（英文）、[更新日志](CHANGELOG_ZH.md)、[贡献指南](CONTRIBUTING.md)、[安全说明](SECURITY.md) 与 [MIT 开源协议](LICENSE)。
