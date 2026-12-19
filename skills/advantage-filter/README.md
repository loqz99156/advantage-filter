# Advantage Filter — 个人优势定位过滤 Skill

把真实经历、稳定能力和高频被求助场景，过滤成**可验证、可内容化、可商业承接**的个人优势定位。

适合个人 IP、自媒体账号、知识服务、咨询服务与 B2B 个人品牌定位；不帮你包装“好听但卖不动”的人设，而是先判断目标市场、需求证据、信任路径和差异化立场。

## 单独安装本 Skill

### 方式 1：使用 `npx skills`（推荐，支持单选安装）

```bash
npx skills add loqz99156/advantage-filter --skill advantage-filter
```

### 方式 2：仅下载本目录（Git Sparse Checkout）

```bash
git clone --filter=blob:none --sparse https://github.com/loqz99156/advantage-filter.git /tmp/af-repo
git -C /tmp/af-repo sparse-checkout set skills/advantage-filter
# 安装到 Claude Code 个人 skills（Codex 可改为 ~/.agents/skills/advantage-filter）
mkdir -p ~/.claude/skills
cp -r /tmp/af-repo/skills/advantage-filter ~/.claude/skills/advantage-filter
rm -rf /tmp/af-repo
```

## 核心机制

- **核心公式**：`个人优势定位 = 真实支点 × 可识别需求 × 内容证明 × 商业承接`；定价权来自 `稳定特质 × 可传播表达 × 明确需求 × 商业承接`。
- **五层定位漏斗 + 竞品替换测试（Substitution Test）**：`真实性 → 需求性 → 传播性 → 稳定性 → 商业性`，再通过把头部同行套入核心观点前检验立场差异，不靠堆头衔内卷。
- **信任证据库（Proof Bank）**：从结果（硬要求 `数字 + 时间周期 + 改变前状态 + 对象` 4 要素）、故事（含“明确帮不了谁及原因”）、固定流程三处补齐证明链。
- **低证据降级**：缺证据时输出「反证诊断卡」或「最小追问卡」（1–4 个关键问题），明确区分 `confirmed` / `hypothesis` / `needs validation`。
- **单一标签训练**：初期约 8/10 内容聚焦同一主标签，稳定验证后再扩 `1+2` 定位。

## 常用调用示例

```text
/advantage-filter 我是一名 B2B SaaS 产品顾问，过去主要帮创业公司做增长和定价，怎么定位？
/advantage-filter 帮我判断“AI 工作流顾问”这个定位能不能做
/advantage-filter 我现在内容很散，既讲职业成长，又讲 AI 工具，还讲读书，帮我收敛主标签
/advantage-filter 帮我改一下主页简介：独立顾问，帮企业做 AI 转型（过去 3 年帮 8 家跨境电商做过客服和选品 AI 落地）
```

> Codex 中可使用 `$advantage-filter` 或 `使用 advantage-filter：...`。

## 配套下游 Skill

定位与 Proof Bank 确认后，本 skill 会输出「定位交接包」。如需系统开展 5×5 证据选题、破圈包装盲审、3 倍离群复盘与多平台规则适配，可按需一并安装同仓库的平级 Skill：[advantage-amplifier](../advantage-amplifier/README.md)（未安装时可先用 `references/method-cards.md` 卡片 9 的轻量示例过渡）。

## 本地校验

```bash
python scripts/validate_skill.py
python scripts/resource_boundary_check.py
python scripts/trigger_eval.py
```
