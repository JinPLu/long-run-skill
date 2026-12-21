# Long Run Skill · 无人值守长跑委托技能

[English](README.md) | **简体中文**

[![版本](https://img.shields.io/badge/版本-v1.1.0-111827)](CHANGELOG_ZH.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![零依赖](https://img.shields.io/badge/依赖-零第三方依赖-16A34A)](#30-秒上手)
[![支持引擎](https://img.shields.io/badge/支持引擎-Codex%20Persistent%20%C2%B7%20Claude%20Code%20%2Fgoal%20%C2%B7%20Antigravity%20%2Fgoal-2563EB)](#30-秒上手)

**别再用 200 行施工清单把过夜 Agent 绑死。交代终态、真红线与放权理由，睡醒直接按一屏 ASCII 地图验收。**

挂一轮 12–24 小时的无人值守长跑，最容易踩进两种极端：只丢一句空泛愿望，模型跑偏十几个小时；写成细密的施工工单，强模型又会被宿主的逐条审计绑死成“清单适配器”，既不敢质疑旧前提，还常因偏小的硬卡时上限把整排 GPU 晾着空转。**Long Run（`long-run`）** 是一个零依赖的 Agent 技能（`SKILL.md`），把长跑委托收束成清晰的两步：

1. **先只读对齐，问清再出稿：** 用社区通用大白话按「核心创新槽位 vs 复用底座」讲清跑完手里多出什么；把真实卡池容量与单价估算并排摆出来由你定算力授权（绝不擅自画小上限）；把 2–3 个真正决定成败的未决项一次问清。
2. **抗压缩失忆的高自由度委托（约 18–25 行）：** 专为每 35–45 分钟压缩重醒一次的 Native/Refreshed Agent 设计——钉住一句话主线与不可降维的能力底线、朴素强对手先行与显式止损覆写令、2–3 条真冻结契约（含独立 `exp/<run-id>` 分支防污染）、抗失忆精简 ASCII 看板，以及**带原始目标书、直读完整活工作树、可见落盘且具止损否决权的跨端审查**。

## 30 秒上手

克隆仓库并一键安装到本机已检测到的 Agent 平台（支持 `Claude Code`、`Codex`、`Cursor`、`Antigravity`、`GitHub Copilot`、`Gemini CLI`、`OpenCode`、`Hermes`、`Kiro`）：

```sh
git clone https://github.com/JinPLu/long-run-skill.git
python3 long-run-skill/scripts/install_skills.py
```

<details>
<summary>更多安装方式（预览目录、自动同步软链接、指定自定义目录或无 Python 直接复制）</summary>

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

起草或复盘长任务时显式调用即可（Claude Code / Antigravity / Cursor 中用 `/long-run`；Codex 中用 `$long-run`）：

```text
# 主线推进型长跑（方向已定，过夜自主执行）
/long-run 帮我起草今晚 16 小时 Codex Persistent 长跑委托书，提升 9B 代码修复模型在 SWE-bench Verified 上的通过率与单价

# 探索定题型长跑（主题未定，翻本地调研笔记 + 跑判别性小实验敲定方向）
/long-run 帮我起草一个 6 小时探索型长跑，结合仓内 research_notes/ 从第一性原理验证两条候选 insight 并定题

# 长跑结束复盘（定位跑偏出在委托书、项目文档还是执行本身）
/long-run 复盘昨晚的进度文件与交付地图，判断中途跑偏到底缺在哪里
```

---

## 实机效果

第 1 步严格只读：用社区通用大白话按贡献层讲清跑完拿到什么、画出明早验收用的同一张一屏 ASCII 地图，并把卡池容量与预计消耗并排摆出交由你拍板算力授权：

![Long Run 长跑对齐与一屏 ASCII 验收地图示例](assets/long-run-demo-zh.png)

---

## 五条核心设计思想

- **给原因，不堆禁令：** 历次长跑跑偏多半来自“只有结论、没有原因”；讲清理由后强模型自己就能推出边界，不用靠密密麻麻的规则兜底。
- **给开放空间，不写施工清单：** Codex 续跑审计、Claude Code 停机裁判与 Antigravity stop hook 会把目标书里的每一行都当硬义务。`long-run` 只交代终态，把具体方法与数据视作“可凭一手证据推翻替换的起点设想”，冻结契约严格收紧在 2–3 条真底线。
- **第一性原理 + 单一贡献槽位：** 明确哪 1 个槽位承载真正的非显然前沿创新（接口/脚手架、核心方法、训练策略、基准与数据），其余层一律直接复用公开基准与近邻工作；全程大白话与「基模 + 改进」命名，拒绝 `D1/L1'''` 等内部暗号。
- **算力账本透明，不擅自画小上限：** 把卡池实际容量（卡数 × 时窗与排队现状）和真实单价估算并排展示；自有/多卡池默认优先提供“窗口内敞开用足 + 空卡/死循环及时释卡”，绝不把最小估算偷偷变成偏小的硬卡时上限。
- **方法完全开放，但严守能力底线与显式止损：** 防止压缩刷新后的 Agent 把生成式大模型/多实体公开基准静默降维成快闭环小回归头或合成模板、削弱基线观测/工具、在已证伪分支上继续沉没数小时，或把上百个探索提交直接推上 `main` / 共享开发分支。
- **对结论盲、绝不对用户目标盲的全仓可见交叉审查：** 把 `Codex` / `Claude Code` / `Antigravity` 的宿主执行机制（[`references/hosts.md`](skills/long-run/references/hosts.md)）与**带原始目标书、直读完整活工作树、落盘可见 `reviews/` 且具 `HOLD/REJECT` 止损否决权的异构审查**及**独立工作树委派执行**（[`references/cross-review.md`](skills/long-run/references/cross-review.md)）彻底打通。

## 两种模式与三大引擎按需挂载

| 内置模块 | 适用场景 |
| --- | --- |
| [`skills/long-run/SKILL.md`](skills/long-run/SKILL.md) | 默认加载 —— 面向压缩重醒 Agent 的委托框架、只读对齐、能力底线与显式止损、算力透明授权、去重目标书 + 抗失忆 ASCII 看板与复盘（约 1,500 词，英文指令自动跟随提问语言）。 |
| [`references/exploratory-runs.md`](skills/long-run/references/exploratory-runs.md) | 探索定题型长跑（建议 4–8h）—— 前 30% 时窗强制广度横扫门禁、全菜单首次异构审查、归一化/跨模型不变性与朴素对手先行、触发即止损与 `exp/<run-id>` 分支隔离。 |
| [`references/hosts.md`](skills/long-run/references/hosts.md) | 三大引擎执行速查表 —— **Codex**（Persistent `<persistent_mode>` 抗沉没与 `codex exec`）、**Claude Code**（`/goal` 仅看对话裁判与 `claude -p`）、**Antigravity**（`/goal` stop hook 与 `agy -p`）。 |
| [`references/cross-review.md`](skills/long-run/references/cross-review.md) | 三端跨 CLI 互调协议 —— 异构配对防呆表、**带原始目标书直读全仓的可见交叉审查**（`reviews/` 留痕 + 止损否决门禁）与**独立工作树跨端委派执行**。 |

## 姊妹项目协同闭环

与 [**Clear-Eyed Skills**](https://github.com/JinPLu/clear-eyed-skills) 天然配套，组成完整的科研与工程迭代闭环：
`clear-eyed-reading`（祛魅读外部论文）→ `clear-eyed-deep-review`（只读审自有项目、选定下一步）→ **`long-run`**（把定好的方向或探索空间委托给 Agent 过夜长跑）。

## 开发维护与许可

运行 `python3 scripts/check_repo.py` 与 `git diff --check` 校验元数据、相对链接、[`evals/cases.yaml`](evals/cases.yaml) 与开源脱敏卫生。实机配图由 [`assets/long-run-demo.html`](assets/long-run-demo.html) 渲染（加 `#en` 切换英文版）。详见 [更新日志](CHANGELOG_ZH.md)、[`CONTRIBUTING.md`](CONTRIBUTING.md)、[`SECURITY.md`](SECURITY.md) 与 [MIT License](LICENSE)。
