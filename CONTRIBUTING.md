# Contributing

感谢帮助维护 Yanxu Story 的官方示例题材包。

1. 修改插件行为前先开 issue：插件 `id`、manifest 权限、资料类型 `key` 与 `rule_id` 是公开契约。
2. 权限保持最小：本包只申请 `story:read` 与 `log`，不要加入 `network`、`notes:write` 或 `storage`。
3. `on_chapter_audit` 只能返回 advisory findings，`severity` 仅限 `error` / `warning` / `info`，绝不能试图阻断作者保存正文。
4. 技能/知识/规则文本必须是原创内容；不要复制第三方提示词、规则编号或示例正文。若引入新的上游来源，更新 `NOTICE` 并保留其许可证原文。
5. 修改 manifest 或规则前先改测试，并跑 `pytest` 与 `ruff check .`。
6. 不要提交发布者私钥；`scripts/pack_plugin.py keygen` 生成的密钥放在被忽略的 `keys/`。
7. 发布由 `v*` tag 触发 CI，用仓库 Actions secret `PLUGIN_SIGNING_KEY` 签名并附上 `SHA256SUMS`。
