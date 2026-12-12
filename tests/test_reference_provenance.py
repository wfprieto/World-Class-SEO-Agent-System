from __future__ import annotations

import json
import shutil
from datetime import date, timedelta
from pathlib import Path

import pytest

from scripts.validate_reference_freshness import validate

ROOT = Path(__file__).resolve().parents[1]
FIXTURE_DATE = date(2026, 7, 12)


def _fixture(tmp_path: Path) -> tuple[Path, dict]:
    (tmp_path / "knowledge").mkdir()
    (tmp_path / "skills").mkdir()
    shutil.copy2(ROOT / "knowledge/reference-registry.json", tmp_path / "knowledge")
    shutil.copytree(ROOT / "knowledge/reference-packs", tmp_path / "knowledge/reference-packs")
    shutil.copy2(ROOT / "skills/skill-catalog.json", tmp_path / "skills")
    registry_path = tmp_path / "knowledge/reference-registry.json"
    payload = json.loads(registry_path.read_text(encoding="utf-8"))
    # Synthetic mutation cases keep a fixed clock independently of real source reviews.
    # The live-repository test below still enforces current freshness and future-date checks.
    for pack in payload["packs"].values():
        pack["verified_at"] = FIXTURE_DATE.isoformat()
    return registry_path, payload


def _write(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload), encoding="utf-8")


def test_each_reference_pack_has_independent_date_owner_sources_and_digest() -> None:
    assert validate(root=ROOT) == []


def test_global_registry_date_cannot_refresh_one_stale_pack(tmp_path: Path) -> None:
    path, payload = _fixture(tmp_path)
    payload["registry_updated_at"] = FIXTURE_DATE.isoformat()
    payload["packs"]["technical-search"]["verified_at"] = "2025-01-01"
    _write(path, payload)

    errors = validate(as_of=FIXTURE_DATE, root=tmp_path)
    assert any("technical-search is stale" in error for error in errors)


def test_pack_content_drift_and_missing_provenance_fail_closed(tmp_path: Path) -> None:
    path, payload = _fixture(tmp_path)
    pack = payload["packs"]["technical-search"]
    pack["content_sha256"] = "0" * 64
    pack["owner"] = ""
    del pack["verified_at"]
    _write(path, payload)

    errors = validate(as_of=FIXTURE_DATE, root=tmp_path)
    assert "technical-search has invalid verified_at" in errors
    assert "technical-search requires an owner" in errors
    assert "technical-search content digest does not match its pack" in errors


def test_pack_validation_accumulates_independent_provenance_defects(
    tmp_path: Path,
) -> None:
    path, payload = _fixture(tmp_path)
    pack = payload["packs"]["technical-search"]
    pack["freshness_class"] = "unknown"
    pack.pop("verified_at")
    pack["owner"] = ""
    pack["path"] = "knowledge/reference-packs/missing.md"
    pack["content_sha256"] = "bad"
    pack["primary_sources"] = []
    _write(path, payload)

    errors = validate(as_of=FIXTURE_DATE, root=tmp_path)

    assert {
        "technical-search has invalid freshness_class",
        "technical-search has invalid verified_at",
        "technical-search requires an owner",
        "technical-search path is missing",
        "technical-search has invalid content_sha256",
        "technical-search requires primary_sources",
    }.issubset(errors)


@pytest.mark.parametrize("age_days", [140, 141])
def test_quarterly_window_remains_140_days(tmp_path: Path, age_days: int) -> None:
    path, payload = _fixture(tmp_path)
    payload["packs"]["technical-search"]["verified_at"] = (
        FIXTURE_DATE - timedelta(days=age_days)
    ).isoformat()
    _write(path, payload)

    errors = validate(as_of=FIXTURE_DATE, root=tmp_path)
    expected = (
        ["technical-search is stale by freshness policy (141 days)"]
        if age_days == 141
        else []
    )
    assert errors == expected


def test_future_verification_date_still_fails_closed(tmp_path: Path) -> None:
    path, payload = _fixture(tmp_path)
    payload["packs"]["technical-search"]["verified_at"] = (
        FIXTURE_DATE + timedelta(days=1)
    ).isoformat()
    _write(path, payload)

    assert validate(as_of=FIXTURE_DATE, root=tmp_path) == [
        "technical-search verified_at is in the future"
    ]


def test_digest_normalizes_crlf_but_rejects_content_edits(tmp_path: Path) -> None:
    path, payload = _fixture(tmp_path)
    _write(path, payload)
    pack_path = tmp_path / payload["packs"]["technical-search"]["path"]
    original = pack_path.read_bytes().replace(b"\r\n", b"\n")
    pack_path.write_bytes(original.replace(b"\n", b"\r\n"))
    assert validate(as_of=FIXTURE_DATE, root=tmp_path) == []

    pack_path.write_bytes(original + b"\nUnreviewed content.\n")
    assert validate(as_of=FIXTURE_DATE, root=tmp_path) == [
        "technical-search content digest does not match its pack"
    ]
