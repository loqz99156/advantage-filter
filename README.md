# Advantage Skills — 个人品牌定位与内容放大 Skill 集合

一套面向个人 IP、自媒体创作者、咨询顾问与知识服务者的 **Agent Skills 集合**（适配 Claude Code、Codex 及兼容 Agent Skills 规范的客户端）。

集合中的每个 Skill 都完全独立，**你可以按需只下载其中一个，也可以整套搭配使用**：

```text
skills/advantage-filter（上游：定位过滤 + 证据盘点 + 最小验证）
        │
        ▼ 定位交接包（主标签 + 受众痛点 + 反共识立场 + Proof Bank + 内容支柱 + 边界）
skills/advantage-amplifier（下游：5×5 证据选题 + 破圈包装 + 离群复盘 + 多平台适配）
```

> 核心原则：**先过滤真伪与商业承接，再放大内容传播**——不包装空泛人设，也不在定位混乱时给泛涨粉日历。

---

## Skill 目录（按需自由选择下载）

| Skill | 阶段 | 解决什么问题 | 独立详情 | 单独安装命令 |
| --- | --- | --- | --- | --- |
| **[advantage-filter](skills/advantage-filter/)** | 上游：定位过滤 | 定位太散、抽象优点发不出内容、缺受众/需求/信任证据、主页表达空泛、想变现但路径不清 | [查看文档](skills/advantage-filter/README.md) · [SKILL.md](skills/advantage-filter/SKILL.md) | `npx skills add loqz99156/advantage-filter --skill advantage-filter` |
| **[advantage-amplifier](skills/advantage-amplifier/)** | 下游：平台放大 | 定好位但发 10 条词穷、专业内容没人看、案例少不知如何复用、想在 X / 小红书 / 公众号 / 视频号安全落地 | [查看文档](skills/advantage-amplifier/README.md) · [SKILL.md](skills/advantage-amplifier/SKILL.md) | `npx skills add loqz99156/advantage-filter --skill advantage-amplifier` |

---

## 如何下载与安装

### 方式 1：按需单选或整套安装（推荐，使用 `npx skills`）

```bash
# 交互式自由勾选想安装的 Skill（或一次性全装）
npx skills add loqz99156/advantage-filter

# 只单独下载 advantage-filter
npx skills add loqz99156/advantage-filter --skill advantage-filter

# 只单独下载 advantage-amplifier
npx skills add loqz99156/advantage-filter --skill advantage-amplifier
```

### 方式 2：手动克隆整套并拷贝到客户端目录

**Claude Code（个人全局 skills）：**

```bash
git clone https://github.com/loqz99156/advantage-filter.git /tmp/advantage-skills
mkdir -p ~/.claude/skills
# 全部安装（如果只想装单个，把 skills/* 换成 skills/advantage-filter 或 skills/advantage-amplifier）
cp -r /tmp/advantage-skills/skills/* ~/.claude/skills/
rm -rf /tmp/advantage-skills
```

**Codex / 兼容 `~/.agents/skills/` 的客户端：**

```bash
git clone https://github.com/loqz99156/advantage-filter.git /tmp/advantage-skills
mkdir -p ~/.agents/skills
# 全部安装（如果只想装单个，把 skills/* 换成对应子目录即可）
cp -r /tmp/advantage-skills/skills/* ~/.agents/skills/
rm -rf /tmp/advantage-skills
```

> 安装后重新打开客户端或开启新会话即可发现本地 skills。如果只想通过 Git 单独拉取某一个文件夹（不克隆其余文件），可点进上方表格中对应 Skill 的 `README.md` 复制单目录 `sparse-checkout` 命令。

---

## 各 Skill 亮点速览

### 1. [advantage-filter](skills/advantage-filter/README.md) — 个人优势定位过滤器
- **反自我感动与低证据降级**：证据不足时输出「反证诊断卡」或「最小追问卡（1–4 个关键问题）」，明确区分 `confirmed` / `hypothesis` / `needs validation`，不强行包装专家人设。
- **信任证据库（Proof Bank）**：从结果（硬要求 `数字 + 时间周期 + 改变前状态 + 对象` 4 要素）、故事（含“明确帮不了谁及原因”）、固定流程三处补齐信任证明链。
- **竞品替换测试（Substitution Test）**：把头部同行名字套进你的核心观点前检验是否撞车，靠立场差距而非堆头衔建立差异化。
- **渐进式加载**：主入口精简至 < 200 行，完整 8 步方案与交付模板放在 `references/complete-plan.md` 按需读取，文末输出标准「定位交接包」。

### 2. [advantage-amplifier](skills/advantage-amplifier/README.md) — 平台运营与内容放大器
- **前置定位门禁**：未确认主标签和真实证据就问“30 天涨粉计划”时，自动拦截并输出「定位前置阻塞卡」，引导先完成上游定位。
- **证据门控 5×5 内容树（Idea Branch）**：`1 个核心观点 × 5 视角 × 5 形式`，每条强制绑定真实证据，配不出来直接划掉，守住 8/10 主标签聚焦纪律。
- **破圈包装与 20 条内容盲审**：首行三类停顿反应、Outcome（替别人改变了什么）vs How（你怎么干活）、转发对象检验。
- **离群复盘与多平台适配**：30 条基线 → 3 倍均值 Outlier 识别 Winning Pattern → 2 周 Remix / 3 个月核验复用；内置 **X / 小红书 / 微信公众号 / 抖音与视频号** 首屏与判重避坑对照表。

---

## 仓库目录结构

```text
advantage-filter/
├── README.md                           # 集合总览、单选下载导航与安装指南
├── LICENSE                             # MIT License
├── scripts/
│   └── validate_all.py                 # 一键校验 skills/ 下全部 Skill
└── skills/
    ├── advantage-filter/               # 独立 Skill：个人优势定位过滤
    │   ├── SKILL.md
    │   ├── README.md
    │   ├── manifest.json
    │   ├── agents/interface.yaml
    │   ├── references/                 # complete-plan / method-cards / execution / models / master-lens / distillation / verification
    │   ├── evals/evals.json
    │   ├── reports/
    │   └── scripts/
    └── advantage-amplifier/            # 独立 Skill：平台运营与内容放大
        ├── SKILL.md
        ├── README.md
        ├── manifest.json
        ├── agents/interface.yaml
        ├── references/                 # idea-branch / packaging-audit / outlier-and-reuse / platform-adapters / verification
        ├── evals/evals.json
        └── scripts/
```

## 本地验证

提交修改前，在仓库根目录一键校验所有 Skill：

```bash
python scripts/validate_all.py
```

也可以进入单个 Skill 目录单独校验：

```bash
python skills/advantage-filter/scripts/validate_skill.py
python skills/advantage-filter/scripts/resource_boundary_check.py
python skills/advantage-filter/scripts/trigger_eval.py
```

## License

MIT License
