import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_manifest_is_schema_3_python_and_least_privilege():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["schema"] == 3
    assert manifest["runtime"] == "python"
    assert manifest["id"] == "genre_male_system_mystery"
    assert manifest["entry"] == "plugin.main:Plugin"
    assert manifest["permissions"] == ["story:read", "log"]
    assert manifest["marketplace"]["official"] is True
    assert manifest["marketplace"]["license"] == "MIT"
    assert "network" not in manifest["permissions"]
    assert "notes:write" not in manifest["permissions"]


def test_manifest_declares_materials_blueprint_fields_and_mounts():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    contributes = manifest["contributes"]
    labels = {item["label"] for item in contributes["material_types"]}
    assert {"金手指规则", "悬疑反转台账"} <= labels
    assert {item["key"] for item in contributes["blueprint_fields"]} == {
        "goldfinger_usage", "shuangdian_beat", "reversal_stage"
    }
    paths = [item["path"] for item in contributes["skills"] + contributes["knowledge"]]
    for path in paths:
        assert (ROOT / path).is_file(), path


def test_license_and_notice_keep_upstream_attribution():
    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
    notice = (ROOT / "NOTICE").read_text(encoding="utf-8")
    assert license_text.startswith("MIT License")
    assert "tance-mang" in license_text
    assert "tance-mang/chinese-webnovel-skills" in notice
    assert "MIT" in notice
