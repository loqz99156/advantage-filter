# Advantage Filter — 个人优势定位与内容放大 Skill 套件

把真实经历、稳定能力和高频被求助场景，过滤成**可验证、可内容化、可商业承接**的个人品牌定位；定位跑通后，通过内置子 Skill **`advantage-amplifier`** 放大为可持续、可复利的多平台内容系统。

```text
advantage-filter（主 Skill：定位过滤 + 证据盘点 + 最小验证）
        │
        ▼ 定位交接包（主标签 + 受众痛点 + 反共识立场 + Proof Bank + 内容支柱 + 边界）
skills/advantage-amplifier（子 Skill：5×5 证据选题 + 破圈包装 + 离群复盘 + 多平台适配）
```

> 不帮你包装“好听但卖不动”的人设，也不在定位混乱时给泛涨粉日历——**先过滤真伪与商业承接，再放大内容传播。**

---

## 核心能力一览

| 阶段 | Skill | 解决什么问题 | 核心机制 |
| --- | --- | --- | --- |
| **上游：定位过滤** | `advantage-filter`（主入口） | 定位太散、抽象优点发不出内容、缺受众/需求/信任证据、主页表达空泛、想变现但路径不清 | 五层定位漏斗、**竞品替换测试**、**Proof Bank（结果 4 要素/故事/流程）**、外显物转换、单一标签训练、`confirmed / hypothesis / needs validation` 证据分层 |
| **下游：平台放大** | `skills/advantage-amplifier`（内置子 Skill） | 定好位但发 10 条词穷、内容专业却没人看、案例少不知如何复用、想在多平台安全落地 | **前置定位门禁**（无定位先拦截回上游）、**5×5 证据门控内容树**、圈外结果包装与 20 条盲审、**3 倍均值离群复盘（Winning Pattern）**、Remix/Rerun 与 X / 小红书 / 公众号 / 视频号规则适配 |

---

## 适用与不适用边界

**适合处理：**
- 个人 IP、自媒体账号、知识服务、咨询 / B2B 服务定位与重定位
- 小红书、X/Twitter、公众号、抖音/视频号的主标签收敛与表达改写
- 从散乱经历、抽象特质（如自信/通透/坚韧）提炼可内容化、可商业化的优势
- 定位确认后的证据门控选题、低互动包装诊断、有限案例复用与多平台适配

**不适合处理：**
- 毫无定位与证据前提的纯流量打法、爆款标题党、蹭热点起号
- 心理测评、MBTI / 职业性格测试、情绪疗愈咨询
- 虚构谷底、夸大履历、包装脆弱经历
- 纯封面作图、文章排版或音视频转写

---

## 安装

### Claude Code

安装到个人 skills（全局可用）：

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/loqz99156/advantage-filter.git ~/.claude/skills/advantage-filter
```

或仅安装到当前项目：

```bash
mkdir -p .claude/skills
git clone https://github.com/loqz99156/advantage-filter.git .claude/skills/advantage-filter
```

### Codex / 兼容 Agent Skills 规范的客户端

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/loqz99156/advantage-filter.git ~/.agents/skills/advantage-filter
```

安装后重新打开客户端或开启新会话即可发现本地 skills。

### 可选：让子 Skill `/advantage-amplifier` 独立作为顶层命令被发现

- **默认开箱即用**：克隆本仓库后，使用 `advantage-filter` 完成定位确认，主 skill 会自动产出「定位交接包」并按需读取内置子 skill `skills/advantage-amplifier/SKILL.md`，无需额外配置。
- **独立顶层触发（可选）**：由于 Claude Code / Codex 默认只扫描 skills 目录一级文件夹，如果你想直接输入 `/advantage-amplifier` 或 `$advantage-amplifier`，给子目录建一条软链接即可：

```bash
# Claude Code（macOS / Linux）
ln -s ~/.claude/skills/advantage-filter/skills/advantage-amplifier ~/.claude/skills/advantage-amplifier

# Codex / ~/.agents/skills（macOS / Linux）
ln -s ~/.agents/skills/advantage-filter/skills/advantage-amplifier ~/.agents/skills/advantage-amplifier
```

> Windows PowerShell 可使用 `Copy-Item -Recurse` 复制 `skills/advantage-amplifier` 到对应 skills 目录，或在开发者模式/管理员终端运行 `New-Item -ItemType SymbolicLink`。

---

## 使用方法

### 1. 上游定位过滤（`advantage-filter`）

在 Claude Code 中用 `/advantage-filter`，在 Codex 中用 `$advantage-filter` 或 `使用 advantage-filter：`：

```text
/advantage-filter 我是一名 B2B SaaS 产品顾问，想做个人 IP，过去主要帮创业公司梳理增长和产品定价，怎么定位？
```

局部定位断点也可以直接问：

```text
/advantage-filter 帮我判断“AI 工作流顾问”这个定位能不能做
/advantage-filter 我现在内容很散，既讲职业成长，又讲 AI 工具，还讲读书，帮我收敛主标签
/advantage-filter 帮我改一下主页简介：独立顾问，帮企业做 AI 转型（过去 3 年帮 8 家跨境电商做过客服和选品 AI 落地）
```

### 2. 下游平台运营与内容放大（`advantage-amplifier`）

带着主定位和真实案例（或上游产出的「定位交接包」）继续放大：

```text
/advantage-amplifier 我已定好主定位“帮中小 B2B SaaS 做定价梳理”，手头有 3 个客户客单价翻倍的真实案例。帮我按小红书平台拆 10 条带证据的内容方向，并避开平台判重坑。
```

```text
/advantage-amplifier 我发了 35 条咨询内容，均值 500 浏览，其中围绕 2 个客户案例写的 4 条跑到了 3000+，帮我提炼 Winning Pattern 和下月 1/3 复用排期。
```

> 如果还没定好主定位就直接问“帮我做 30 天涨粉计划”，子 skill 会触发**前置定位门禁**，拦截泛涨粉套路并引导先走 `advantage-filter`。

---

## 输入什么效果最好

不用一次性写长文，先给能改变判断的事实：

- 你现在的身份、行业和真实经历
- 别人反复找你帮忙的具体问题
- 你做成过的真实结果（尽量含 **数字 + 时间周期 + 改变前状态 + 对象**）
- 已有的内容反馈、私信、咨询、成交或转介绍
- 你所在领域大家都在做、但你绝对不会做什么（用于提炼差异化立场）
- 你想服务谁、不想碰什么边界、希望承接哪种商业结果

证据不足时，skill 会明确区分 `confirmed` / `hypothesis` / `needs validation`，先给缺口与验证动作，不强行包装人设。

---

## 输出形态与真实示例

`advantage-filter` 按当前断点输出最小有用形态（不同时堆砌）：

- **定位判断卡**：受众、需求、信任路径和下一步明确时输出
- **反证诊断卡**：方向存疑、风险高或证据不足时输出
- **最小追问卡**：缺失事实会改变判断时，只问 1–4 个关键问题（能问 1 个决定的只问 1 个）
- **表达改写**：主页简介 / 一句话定位的 1–3 个版本与取舍理由
- **完整定位方案**：仅在明确要求完整方案时按需加载 `references/complete-plan.md` 交付，并在文末生成「定位交接包」

### 示例：判断定位能不能做（反证诊断卡）

输入：

```text
/advantage-filter 我想做“普通人的 AI 自动化教练”，目前没有课程，但有 3 个朋友让我帮他们搭过 Notion + Claude 工作流，这个方向能做吗？
```

典型输出：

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

---

## 核心方法原则

- **核心公式**：`个人优势定位 = 真实支点 × 可识别需求 × 内容证明 × 商业承接`，定价权来自 `稳定特质 × 可传播表达 × 明确需求 × 商业承接`。
- **先市场后故事**：兴趣不是需求，用户自述目标不是市场需求证据；没有需求证据不继续打磨人设词。
- **差异化靠立场不靠堆资历**：通过**竞品替换测试（Substitution Test）**——把头部同行名字套在你的核心观点前，撞车就重写观点，履历只用来让人相信观点。
- **信任来自具体证据库（Proof Bank）**：从结果（4 要素具体化）、故事（含“你明确帮不了谁及原因”）、固定流程三处沉淀可展示证明链。
- **写“带来的改变”而非“你怎么干”**：抽象优点与圈内工作手法都必须翻译成受众看得懂的结果收益。
- **单点打穿再扩圈**：初期约 8/10 内容聚焦单一主标签（前 50–100 条），标签稳定后再扩展 `1+2` 定位，严禁证据不足时强行扩副定位。
- **证据门控放大**：下游延伸的每条选题都必须绑定真实证据，无证据直接划掉；离群复用必须遵守目标平台的判重与首屏规则。

---

## 目录结构

```text
advantage-filter/
├── SKILL.md                        # 主 skill 入口（高频决策、分流与默认卡片）
├── manifest.json                   # 元信息、输出契约与子 skill 声明
├── agents/interface.yaml           # 通用 agent 接口声明
├── references/                     # 主 skill 按需加载参考
│   ├── complete-plan.md            # 完整 8 步定位方案、交付模板与定位交接包
│   ├── method-cards.md             # 10 张方法卡（含 Proof Bank、竞品替换测试、轻验证示例）
│   ├── execution.md                # 执行动作链与通过/停止标准
│   ├── models.md                   # 5 个核心抽象模型
│   ├── master-lens.md              # 后台压力测试拷问清单
│   ├── distillation.md             # 方法论反向抽象蒸馏
│   └── verification.md             # 交付前质量验收
├── skills/
│   └── advantage-amplifier/        # 内置下游子 skill（平台运营与内容放大）
│       ├── SKILL.md                # 前置定位门禁、路径分流与运营卡片
│       ├── references/             # idea-branch / packaging-audit / outlier-and-reuse / platform-adapters / verification
│       ├── evals/evals.json        # 正负向触发与前置门禁评估样例
│       ├── scripts/                # 子 skill 校验脚本
│       └── README.md               # 子 skill 详细说明
├── evals/evals.json                # 主 skill 正负向触发与场景评估样例
├── reports/                        # 基线行为、风险画像与质量评分卡
└── scripts/                        # 主 skill 本地校验脚本
```

## 本地验证

修改主 skill 或子 skill 后，提交前建议运行全部校验脚本（任意目录运行均可）：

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

## License

MIT License
