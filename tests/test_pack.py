import io
import json
import sys
import zipfile
from pathlib import Path

import pytest
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import pack_plugin  # noqa: E402


def test_keygen_pack_and_verify_round_trip(tmp_path):
    key = tmp_path / "key.json"
    pack_plugin.keygen(key)
    assert key.stat().st_mode & 0o777 == 0o600
    fingerprint = json.loads(key.read_text(encoding="utf-8"))["fingerprint"]

    out = pack_plugin.pack(ROOT, key, tmp_path / "genre_male_system_mystery.yxplugin")
    verified = pack_plugin.verify_package(out.read_bytes())

    assert verified["manifest"]["id"] == "genre_male_system_mystery"
    assert verified["fingerprint"] == fingerprint
    assert "plugin/main.py" in verified["files"]
    assert "knowledge/tropes.json" in verified["files"]
    assert "skills/system-mystery-flow/SKILL.md" in verified["files"]
    assert "manifest.json" not in verified["files"]
    assert "tests/test_pack.py" not in verified["files"]
    assert "LICENSE" in verified["files"]
    assert "NOTICE" in verified["files"]


def test_tampered_mounted_skill_is_rejected(tmp_path):
    key = tmp_path / "key.json"
    pack_plugin.keygen(key)
    out = pack_plugin.pack(ROOT, key, tmp_path / "pkg.yxplugin")
    with zipfile.ZipFile(io.BytesIO(out.read_bytes())) as source:
        entries = {info.filename: source.read(info) for info in source.infolist()}
    entries["skills/system-mystery-flow/SKILL.md"] += b"\ntampered\n"
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        for name, content in entries.items():
            archive.writestr(name, content)
    with pytest.raises(pack_plugin.PackageError) as caught:
        pack_plugin.verify_package(buffer.getvalue())
    assert caught.value.code == "invalid_signature"


def test_signed_zip_matches_host_ed25519_payload(tmp_path):
    key = tmp_path / "key.json"
    pack_plugin.keygen(key)
    out = pack_plugin.pack(ROOT, key, tmp_path / "pkg.yxplugin")
    material = json.loads(key.read_text(encoding="utf-8"))
    private = Ed25519PrivateKey.from_private_bytes(__import__("base64").b64decode(material["private_key"]))
    verified = pack_plugin.verify_package(out.read_bytes())
    payload = {
        "schema": 1,
        "manifest": verified["manifest"],
        "files": verified["files"],
    }
    import base64
    with zipfile.ZipFile(io.BytesIO(out.read_bytes())) as archive:
        signature = json.loads(archive.read("signature.json").decode("utf-8"))
    private.public_key().verify(
        base64.b64decode(signature["signature"]), pack_plugin.canonical_json(payload)
    )
