# Trigger Eval Report

Skill: `advantage-filter`

## Route boundary

Use this skill for personal advantage positioning: finding a true, audience-legible, content-provable, commercially supportable positioning direction from real experience, stable ability, high-frequency help scenarios, or account label confusion.

Do not route here as the primary skill when the user asks only for platform growth tactics, publishing operations, visual assets, article ingestion, transcription, or pure formatting.

## Positive trigger examples

| Prompt pattern | Expected route reason |
| --- | --- |
| “我适合做什么账号？” | Core low-evidence positioning diagnosis |
| “我的经历很多但方向很散” | Material extraction and funnel filtering |
| “我很通透/自信/坚韧，怎么做成内容？” | Abstract trait externalization |
| “账号内容太散，平台识别不了我” | Single-label training and account positioning |
| “我想把个人优势做成咨询/服务” | Commercial handoff and demand validation |

## Negative / near-neighbor examples

| Prompt pattern | Preferred route |
| --- | --- |
| “帮我做小红书 30 天涨粉计划” | 平台起号 / 内容增长类 skill（仅当定位是前置断点时说明需先收敛主标签） |
| “帮我排版公众号文章” | 公众号排版 / 文档格式化类 skill |
| “把这个视频转文字” | 音视频转写类 skill |
| “生成小红书封面图” | 封面 / 社交卡片视觉生成类 skill |
| “给我 100 个爆款标题” | 内容增长 / 爆款运营类 skill（除非用于验证具体定位假设） |
| “帮我做 MBTI / 性格测评” | 心理测评 / 性格测试类工具，不属于本 skill 边界 |

## Confusion risks

- Full account/positioning plan requests should enter this skill's complete path only when explicitly requested; do not overproduce on partial requests.
- Creator-system or platform-growth requests overlap in audience but should stay here only when the bottleneck is advantage positioning or evidence filtering.
- platform launch experts: own platform-specific growth mechanics after positioning is clear.

## Eval coverage status

- Positive trigger evals: covered in `evals/evals.json` (`should_trigger: true`).
- Negative trigger evals: covered in `evals/evals.json` (`should_trigger: false`).
- Static metadata and frontmatter boundary checks: verified via `scripts/trigger_eval.py`.
- Live LLM semantic routing benchmark: run externally against your target client/model.
