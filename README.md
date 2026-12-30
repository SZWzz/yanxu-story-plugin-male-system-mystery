# 男频系统流与悬疑反转题材包 — `genre_male_system_mystery`

Yanxu Story 的官方示例题材包 #1（schema 3，`runtime: "python"`）。申请权限仅 `story:read` 与 `log`：不联网、不改写正文、不写插件私有存储。

## 它提供什么

- **资料类型模板**（同步进项目 Vault，实例数据随项目备份导出）：
  - **金手指规则**（world_rule）：获得条件、升级条件、代价、冷却（number）、启用（boolean）、触发模式（select：主动 / 被动）
  - **悬疑反转台账**（term）：表层误导、真实因果、揭示章
- **章节蓝图字段槽**：`goldfinger_usage`（金手指使用）、`shuangdian_beat`（爽点节拍）、`reversal_stage`（反转阶段）
- **只读技能**：`system-mystery-flow` —— 写前核对 → 正文阶段 → 写后自查
- **只读知识**：`knowledge/tropes.json`（套路词典）、`knowledge/craft.md`（写法札记）
- **`on_chapter_audit` 章节审计钩子**：读取只读快照（当前章正文 + 当前章节蓝图 + 项目资料台账），返回标准 advisory findings：
  - `goldfinger_cost_missing`（warning）：触发了金手指但台账未登记“代价”
  - `goldfinger_cooldown_missing`（info）：金手指规则台账未填写“冷却”
  - `reversal_setup_missing`（warning）：涉及反转/揭示但台账未登记“表层误导 / 真实因果 / 揭示章”

所有 findings 由宿主加 `plugin.genre_male_system_mystery.` 前缀入库 `story_audits`，可逐条 waive，**绝不阻断作者保存正文**。资源消耗台账沿用宿主既有资源仓储，不在本包内另存一份。

## 安装

下载 Release 里的 `.yxplugin`，在 Yanxu Story 打开 **设置 → 插件 → 安装插件**，确认发布者指纹与申请权限后再信任启用。

## 审计契约（`plugin/rules.py`）

`Plugin.on_chapter_audit(snapshot)` 调用纯函数 `audit_chapter(snapshot, materials=None)`：

- 输入 `snapshot`：`chapter_id`、`prose`、`blueprint`（可含 `plugin_fields.genre_male_system_mystery`）、`materials`（按资料类型标签读取的项目资料字段）。
- 输出 `{"handled": True, "findings": [{"rule_id", "severity", "message", "source"}]}`；`severity` 只在 `{"error", "warning", "info"}` 内。
- 无第三方依赖，纯确定性判断，不调用模型。

## 开发

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest
ruff check .
```

## 打包与签名

```bash
python scripts/pack_plugin.py keygen --out keys/publisher.json
python scripts/pack_plugin.py pack . --key keys/publisher.json \
  --out dist/genre_male_system_mystery-1.0.0.yxplugin
python scripts/pack_plugin.py inspect dist/genre_male_system_mystery-1.0.0.yxplugin
```

发布流程在 tag `v*` 上使用仓库 Actions secret `PLUGIN_SIGNING_KEY`；私钥不进入仓库。本仓库 `scripts/pack_plugin.py` 支持 schema 1–3 的打包、验签与 inspect（包括 `skills/`、`knowledge/`、`material_types`、`blueprint_fields`）。

## 来源与许可

- 方法论思路参考：`tance-mang/chinese-webnovel-skills`（MIT，Copyright (c) 2026 tance-mang），上游许可原文保留在 [LICENSE](LICENSE)，归属说明见 [NOTICE](NOTICE)。
- 本仓库内所有技能指令、知识文本、规则代码与 manifest 模板均为 Yanxu Story 为 schema 3 插件格式原创编写，未复制上游提示词、规则编号或示例正文。
- 本插件采用 MIT 许可；Yanxu Story 应用另行授权。
