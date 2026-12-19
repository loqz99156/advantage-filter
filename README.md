# 个人优势定位方法 Skill

把真实经历、稳定能力和高频被求助场景，过滤成可验证、可内容化、可商业承接的个人优势定位。

这个 skill 适合个人 IP、自媒体账号、知识服务、咨询服务和个人品牌定位。它不帮你包装一个好听的人设，而是先判断目标市场、需求证据和信任路径，再决定什么优势值得成为主定位。

## 它解决什么问题

很多定位问题不是表达问题，而是证据问题：

- 你有很多经历，但不知道哪一段能变成内容资产。

- 你知道自己有优势，但说出来像抽象形容词。

- 账号内容很散，用户和平台都记不住你。

- 你想做咨询、服务、课程或陪跑，但不确定谁会买单。

- 你有一个方向，但缺少需求证据、信任证据或商业承接路径。

Advantage Filter 会把定位拆成四个硬条件：

```text
真实支点 × 可识别需求 × 内容证明 × 商业承接
```

它会优先判断方向是否成立，而不是直接输出漂亮标签。

## 适用场景

适合用它处理：

- 个人 IP 定位

- 自媒体账号定位

- 小红书、抖音、视频号、公众号、X/Twitter 等账号的主标签判断

- 知识服务、咨询服务、陪跑服务的定位初筛

- 个人经历、能力、行业经验、审美判断的优势提炼

- 内容太散、商业路径不清、受众不清的问题诊断

- 主页简介、一句话定位、账号表达的局部改写

不适合用它处理：

- 纯流量打法、爆款标题、平台运营技巧

- 心理测评或职业性格测试

- 情绪疗愈类咨询

- 没有任何市场验证的直接产品包装

- 虚构谷底、夸大履历、包装脆弱经历

## 安装

### Claude Code：安装到个人 skills

适合你想在 Claude Code 的所有项目里使用这个 skill。

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/loqz99156/advantage-filter.git ~/.claude/skills/advantage-filter
```

### Claude Code：安装到当前项目

适合你只想在某个 Claude Code 项目里使用它。

```bash
mkdir -p .claude/skills
git clone https://github.com/loqz99156/advantage-filter.git .claude/skills/advantage-filter
```

### Codex / 兼容 Agent Skills 规范的客户端：安装到个人 skills

适合你想在 Codex 或其他支持 `~/.agents/skills/` 目录的客户端里使用同一套定位方法。

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/loqz99156/advantage-filter.git ~/.agents/skills/advantage-filter
```

安装后，重新打开客户端或开启一个新会话，让其重新发现本地 skills。

## 使用方法

### Claude Code

在 Claude Code 里直接调用：

```text
/advantage-filter 我是一名 B2B SaaS 产品顾问，想做个人 IP，过去主要帮创业公司梳理增长和产品定价，怎么定位？
```

也可以用自然语言提出局部问题：

```text
/advantage-filter 帮我判断“AI 工作流顾问”这个定位能不能做
```

```text
/advantage-filter 我现在内容很散，既讲职业成长，又讲 AI 工具，还讲读书，帮我收敛主标签
```

```text
/advantage-filter 帮我改一下主页简介：独立顾问，帮企业做 AI 转型
```

### Codex

在 Codex 里可以用 `$advantage-filter` 或直接点名调用：

```text
$advantage-filter 我是一名 B2B SaaS 产品顾问，想做个人 IP，过去主要帮创业公司梳理增长和产品定价，怎么定位？
```

```text
使用 advantage-filter：帮我判断“AI 工作流顾问”这个定位能不能做
```

如果你的运行环境支持 slash command，也可以用：

```text
/advantage-filter 帮我收敛账号主标签
```

## 输入什么效果最好

你不用一次性写完整方案。先给能改变判断的事实：

- 你现在的身份、行业和主要经历

- 别人经常因为什么问题找你

- 你做成过什么案例、项目或结果

- 你已有的内容反馈、私信、咨询、成交或转介绍

- 你想服务谁，不想服务谁

- 你希望最后承接什么：咨询、服务、课程、陪跑、职业机会或商业合作

如果证据不足，skill 会先输出缺口和验证动作，而不是强行给定位。

## 输出形式

Advantage Filter 会根据当前问题选择最小有用输出。

### 定位判断卡

当受众、需求证据、信任路径和下一步动作基本明确时，它会输出：

- 结论

- 为什么可能成立

- 当前最大断点

- 建议表达

- 先验证的动作

- 通过 / 停止信号

### 反证诊断卡

当方向可能不成立、证据不足或风险很高时，它会输出：

- 为什么现在不该直接定定位

- 最大风险

- 不能直接采用的假设

- 可能路径

- 现在只验证一个事实

### 最小追问卡

当缺失信息会改变判断时，它只追问关键问题，不跑完整访谈流程。

### 完整定位方案

只有你明确要求“完整定位方案 / 账号方案 / 重定位方案 / 系统梳理”时，它才会进入完整方案路径，输出：

- 需求初筛

- 定位目标

- 人生素材矩阵

- 主支点判断

- 外显物转换

- 定位过滤表

- 账号定位结构

- 内容栏目与种子选题

- 商业承接路径

- 风险边界

## 示例

### 判断定位能不能做

```text
/advantage-filter 我想做“普通人的 AI 自动化教练”，目前没有课程，但有 3 个朋友让我帮他们搭过 Notion + Claude 工作流，这个方向能做吗？
```

典型输出（反证诊断卡）：

```markdown
**暂不定定位：** “普通人的 AI 自动化教练”受众过泛、需求证据不足，且当前只有熟人帮搭经验，尚不足以支撑“教练/卖课”定位。

**最大风险：** “普通人”没有统一痛点和付费意愿，大概率出现点赞收藏低或只问免费教程、不愿付费。

**不能直接采用的假设：**
- confirmed: 你具备帮他人搭建 Notion + Claude 工作流的实操交付能力（已有 3 个熟人案例）。
- hypothesis: 陌生用户愿意为通用“AI 自动化”买单，且需要“教练”形态交付。

**可能路径（needs validation）：**
A. 切具体职业场景的工作流搭建服务（如自媒体/运营/自由职业者），成立条件是 3 位朋友集中在同类高频任务。
B. 记录型实操账号（拆解真实搭建案例），成立条件是能持续产出 20 条以上前后对比案例。

**现在只验证一个事实：** 那 3 位朋友具体让你解决了哪一个重复耗时任务，他们是否愿意为同类场景付费或转介绍？
```

### 从很多经历里提炼主线

```text
/advantage-filter 我做过品牌、电商、AI 工具和自由职业，现在想做账号，但不知道该讲哪条线。我有几个客户问过我怎么用 AI 提高内容产出。
```

你会得到候选方向排序，并看到每个方向的证据强度、受众清晰度、内容持续性和商业承接风险。

## 方法原则

这个 skill 遵守几条硬规则：

- 先判断市场需求，再挖个人故事。

- 兴趣不能直接当定位，外部需求证据更重要。

- 抽象优势必须翻译成内容栏目、用户收益和商业线索。

- 没有信任证据时，先补证明链，不包装专家人设。

- 反差叙事只是放大器，不是必选项。

- 每个定位建议都要说明：为什么可能成立、为什么可能不成立、哪个事实会推翻它。

## 目录结构

```text
advantage-filter/
├── SKILL.md                        # 主 skill 入口（高频决策、分流与默认卡片）
├── manifest.json                   # 元信息、输出契约与子 skill 声明
├── agents/interface.yaml           # 通用 agent 接口声明
├── references/                     # 按需加载：完整方案、方法卡、执行、模型、验收等
├── skills/
│   └── advantage-amplifier/        # 内置下游子 skill（平台运营与内容放大）
├── evals/evals.json                # 正负向触发与场景评估样例
├── reports/                        # 基线行为、风险画像与质量评分卡
└── scripts/                        # 本地结构、资源边界与触发元数据校验脚本
```

## 本地验证

如果你修改了主 skill 或子 skill 内容，建议在提交前运行：

```bash
# 校验主 skill（advantage-filter）
python scripts/validate_skill.py
python scripts/resource_boundary_check.py
python scripts/trigger_eval.py

# 校验内置子 skill（advantage-amplifier）
python skills/advantage-amplifier/scripts/validate_skill.py
python skills/advantage-amplifier/scripts/resource_boundary_check.py
python skills/advantage-amplifier/scripts/trigger_eval.py
```

这些脚本会检查包结构、渐进式加载资源边界、核心公式一致性、frontmatter 触发边界以及评估集元数据覆盖率（从任意目录运行均可）。

## 内置下游子 Skill：`advantage-amplifier`

`advantage-filter` 专注**上游定位过滤、证据盘点与最小验证**；同仓库下的 [skills/advantage-amplifier/](skills/advantage-amplifier/README.md) 专注**定位确认后的平台运营与内容放大**（5×5 证据门控选题、破圈包装盲审、3 倍离群复盘、Remix/Rerun 与 X / 小红书 / 公众号 / 视频号多平台适配）。

两种使用方式：

1. **开箱即用（推荐）**：按上面命令直接克隆本仓库后，使用 `advantage-filter` 完成定位确认，主 skill 会产出「定位交接包」并自动按需读取内置子 skill `skills/advantage-amplifier/SKILL.md`，无需额外配置。
2. **可选：让 `/advantage-amplifier` 独立作为顶层 Skill 被客户端发现**：由于 Claude Code / Codex 默认只扫描 skills 目录下一级文件夹，如果你想不经过主 skill 直接调用 `/advantage-amplifier` 或 `$advantage-amplifier`，给子目录建一条软链接即可：

```bash
# Claude Code（macOS / Linux）
ln -s ~/.claude/skills/advantage-filter/skills/advantage-amplifier ~/.claude/skills/advantage-amplifier

# Codex / ~/.agents/skills（macOS / Linux）
ln -s ~/.agents/skills/advantage-filter/skills/advantage-amplifier ~/.agents/skills/advantage-amplifier
```

> Windows PowerShell 可使用 `Copy-Item -Recurse` 复制 `skills/advantage-amplifier` 到对应 skills 目录，或以管理员/开发者模式运行 `New-Item -ItemType SymbolicLink`。

## License

MIT License
