from conftest import load_plugin


def _plugin():
    return load_plugin().Plugin()


def test_on_chapter_audit_returns_handled_findings():
    result = _plugin().on_chapter_audit(
        snapshot={
            "chapter_id": "ch_1",
            "prose": "林砚激活系统面板，没有返回任何代价。",
            "blueprint": {"plugin_fields": {"genre_male_system_mystery": {"goldfinger_usage": "面板觉醒"}}},
        }
    )
    assert result["handled"] is True
    assert any(item["rule_id"] == "goldfinger_cost_missing" for item in result["findings"])
    assert {item["severity"] for item in result["findings"]} <= {"error", "warning", "info"}


def test_audit_is_silent_for_plain_chapter_without_goldfinger_trigger():
    result = _plugin().on_chapter_audit(snapshot={"prose": "清晨，渡口起了雾。"})
    assert result == {"handled": True, "findings": []}


def test_goldfinger_with_declared_cost_does_not_warn_about_cost():
    result = _plugin().on_chapter_audit(
        snapshot={
            "prose": "林砚激活系统面板。",
            "blueprint": {"plugin_fields": {"genre_male_system_mystery": {"goldfinger_usage": "面板觉醒"}}},
            "materials": [
                {"type_key": "goldfinger_rules", "fields": {"代价": "消耗一年寿元", "冷却": 3}}
            ],
        }
    )
    rules = {item["rule_id"] for item in result["findings"]}
    assert "goldfinger_cost_missing" not in rules
    assert "goldfinger_reversal_setup_missing" not in rules


def test_reversal_reveal_without_ledger_row_warns_for_setup():
    result = _plugin().on_chapter_audit(
        snapshot={
            "prose": "他终于揭晓了真凶，真相大白。",
            "blueprint": {"plugin_fields": {"genre_male_system_mystery": {"reversal_stage": "揭示"}}},
            "materials": [],
        }
    )
    assert any(item["rule_id"] == "reversal_setup_missing" for item in result["findings"])
