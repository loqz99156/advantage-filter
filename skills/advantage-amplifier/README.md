# Advantage Amplifier — 个人品牌平台运营与内容放大 Skill

把已经验证过的个人品牌主定位与证据库（Proof Bank），放大成可持续产出、可被陌生人看懂、可复利复用的多平台内容增长系统。

它是 [advantage-filter](https://github.com/loqz99156/advantage-filter) 的**配套下游 Skill**：

```text
advantage-filter（上游：定位过滤 + 证据盘点）
        │
        ▼ 定位交接包（主定位 + 目标受众 + 反共识立场 + Proof Bank + 内容支柱）
advantage-amplifier（下游：证据选题 + 破圈包装 + 离群复盘 + 多平台放大）
```

## 它解决什么问题

- 主定位定好了，但发完 10 条内容就词穷，不知道怎么围绕单一标签连发 50–100 条。
- 专业能力很强，但发出去的内容像行业内部笔记，陌生人划走、没有收藏私信。
- 受保密协议或案例数量限制，只有 2–3 个可公开结果，不知道怎么反复榨出价值。
- 账号发了 30+ 条流量忽高忽低，不知道哪类内容才是真正的胜出模式（Winning Pattern）。
- 想把一套有效内容打法同步落到 X / 小红书 / 公众号 / 视频号，但不想踩跨平台判重限流坑。

## 核心机制

1. **前置定位门禁**：未确认主标签和真实证据前，拒绝输出泛涨粉日历，先拦截并引导回 `advantage-filter`。
2. **证据门控 5×5 内容树（Idea Branch）**：把 1 个核心观点拆成 `5 视角 × 5 形式`，每条强制绑定真实证据，配不出来先划掉。
3. **破圈包装与 20 条盲审**：用首行三类停顿反应、Outcome（带来的改变）vs How（你怎么干活）、转发对象检验排查低互动根因。
4. **3 倍离群复盘与 Remix / Rerun**：30 条基线 → 3 倍均值 Outlier 四维打标 → Winning Pattern → 2 周改写 / 3 个月核验复发（0 数据新号可先借 3 个略大同行样本冷启动）。
5. **多平台规则适配**：区分 X / Twitter、小红书、微信公众号、抖音/视频号的首屏载体、放大信号与判重红线。

## 安装与启用

本 skill 是 [advantage-filter](https://github.com/loqz99156/advantage-filter) 仓库的内置子 skill（位于 `skills/advantage-amplifier/`）：

1. **随主 skill 自动使用（零额外配置）**：克隆 `advantage-filter` 后，主 skill 在定位确认后会自动读取本目录下的 `SKILL.md`。
2. **可选：挂载为独立顶层 Skill（支持直接输入 `/advantage-amplifier` 或 `$advantage-amplifier`）**：

```bash
# Claude Code（macOS / Linux）
ln -s ~/.claude/skills/advantage-filter/skills/advantage-amplifier ~/.claude/skills/advantage-amplifier

# Codex / ~/.agents/skills（macOS / Linux）
ln -s ~/.agents/skills/advantage-filter/skills/advantage-amplifier ~/.agents/skills/advantage-amplifier
```

## 使用方法

### 配合上游定位交接包使用

```text
/advantage-amplifier 这是我用 advantage-filter 产出的定位交接包：[粘贴主标签、Proof Bank 和内容支柱]。帮我按小红书平台拆 10 条带真实证据的内容方向，并给出封面标题思路。
```

### 诊断低互动内容

```text
/advantage-amplifier 我在 X 上主讲“跨境电商 AI 客服工作流”，交付过 8 家客户，但最近 10 条讲配置细节的帖子只有几十浏览，帮我做包装诊断并改写开头。
```

### 有限案例离群复盘与复用

```text
/advantage-amplifier 我发了 35 条 B2B 定价咨询内容，均值 500 浏览，其中围绕 2 个客户翻倍案例写的 4 条跑到了 3000+，帮我提炼 Winning Pattern 和下月 1/3 复用排期。
```

## 目录结构

```text
advantage-amplifier/
├── SKILL.md                    # skill 主入口（前置门禁、路径分流与输出卡片）
├── manifest.json               # 元信息、上下游交接契约与边界说明
├── agents/interface.yaml       # 通用 agent 接口声明
├── references/
│   ├── idea-branch.md          # 5×5 证据门控内容树
│   ├── packaging-audit.md      # 破圈包装与 20 条内容盲审
│   ├── outlier-and-reuse.md    # 3 倍离群复盘、冷启动借镜与 Remix/Rerun
│   ├── platform-adapters.md    # X / 小红书 / 公众号 / 视频号规则适配
│   └── verification.md         # 交付前质量终检
├── evals/evals.json            # 正负向触发与前置门禁评估样例
└── scripts/                    # 本地校验脚本
```

## 本地验证

```bash
python scripts/validate_skill.py
python scripts/resource_boundary_check.py
python scripts/trigger_eval.py
```

## License

MIT License
