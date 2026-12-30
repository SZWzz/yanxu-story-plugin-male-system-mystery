# Security

## Reporting

请在本仓库私开 security advisory，或联系维护者；不要在公开 issue 报告漏洞。

## Plugin model

Yanxu Story 会验证 `.yxplugin` 的 Ed25519 签名、按离线方式处理依赖并在受限环境加载运行插件；没有可用 OS 沙箱的平台会明确拒绝启动 Python 插件。

本插件：

- 只申请 `story:read` 与 `log`：不联网、不写正文、不写插件私有存储；
- 审计钩子只读取宿主提供的只读章快照（当前章正文、当前章蓝图、项目资料台账摘要）；
- 返回的 findings 仅作建议，宿主强制限制严重度并加 `plugin.<id>.` 前缀入库，绝不阻断保存。

若发布者签名密钥泄漏，请在宿主信任库撤销对应指纹并发布新版本；不要提交私钥。
