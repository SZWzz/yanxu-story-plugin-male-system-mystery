# Changelog

## 1.0.0 — 2026-12-30

- 初始独立仓库发布（schema 3，`runtime: "python"`，权限仅 `story:read` + `log`）。
- 资料类型模板：金手指规则（获得条件 / 升级条件 / 代价 / 冷却 / 启用 / 触发模式）、悬疑反转台账（表层误导 / 真实因果 / 揭示章）。
- 章节蓝图字段槽：`goldfinger_usage`、`shuangdian_beat`、`reversal_stage`。
- 只读技能 `system-mystery-flow`；只读知识 `tropes.json`、`craft.md`。
- `on_chapter_audit` 确定性审计：代价缺失 / 冷却缺失 / 反转铺垫缺失三类 advisory findings。
- 自带 `scripts/pack_plugin.py`（支持 schema 3 打包/验签/inspect）、pytest 测试与 GitHub Actions CI / Release 工作流。
