"""Unit tests with mocked metadata for tools/check_licenses.py."""

from email.message import Message
from importlib import metadata
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools import check_licenses


def make_meta(
    version: str = "1.0.0",
    license_expr: str | None = None,
    license_field: str | None = None,
    classifiers: list[str] | None = None,
) -> Message:
    msg = Message()
    msg["Version"] = version
    if license_expr is not None:
        msg["License-Expression"] = license_expr
    if license_field is not None:
        msg["License"] = license_field
    for clf in classifiers or []:
        msg["Classifier"] = clf
    return msg


def test_parse_requirements_ignores_comments_and_versions(tmp_path: Path) -> None:
    req = tmp_path / "requirements.txt"
    req.write_text(
        "# Core deps\nrequests>=2.31.0\nflask==3.0.0 # web\n\n-r extra.txt\nclick[extra]>=8.1\n",
        encoding="utf-8",
    )
    assert check_licenses.parse_requirements(req) == ["requests", "flask", "click"]


def test_check_packages_permissive_ok(monkeypatch, tmp_path: Path) -> None:
    req = tmp_path / "requirements.txt"
    req.write_text("requests>=2.31.0\nflask>=3.0.0\n", encoding="utf-8")

    fake_db = {
        "requests": make_meta("2.32.0", license_expr="Apache-2.0"),
        "flask": make_meta("3.1.0", classifiers=["License :: OSI Approved :: BSD License"]),
    }
    monkeypatch.setattr(metadata, "metadata", lambda name: fake_db[name])

    results = check_licenses.check_packages(req)
    assert len(results) == 2
    assert results[0] == {
        "package": "requests",
        "version": "2.32.0",
        "license": "Apache-2.0",
        "status": "OK",
    }
    assert results[1]["license"] == "BSD License"
    assert results[1]["status"] == "OK"


def test_check_packages_flags_copyleft_gpl_agpl_lgpl(monkeypatch, tmp_path: Path) -> None:
    req = tmp_path / "requirements.txt"
    req.write_text("pkg_gpl\npkg_agpl\npkg_lgpl\n", encoding="utf-8")

    fake_db = {
        "pkg_gpl": make_meta("1.0", license_expr="GPL-3.0-only"),
        "pkg_agpl": make_meta("2.0", license_field="AGPL-3.0"),
        "pkg_lgpl": make_meta("3.0", classifiers=["License :: OSI Approved :: GNU Lesser General Public License v3 (LGPLv3)"]),
    }
    monkeypatch.setattr(metadata, "metadata", lambda name: fake_db[name])

    results = check_licenses.check_packages(req)
    assert all(row["status"] == "COPYLEFT" for row in results)


def test_check_packages_flags_unknown_and_missing(monkeypatch, tmp_path: Path) -> None:
    req = tmp_path / "requirements.txt"
    req.write_text("mystery\nabsent\n", encoding="utf-8")

    def fake_metadata(name: str):
        if name == "mystery":
            return make_meta("0.1.0", license_field="UNKNOWN")
        raise metadata.PackageNotFoundError(name)

    monkeypatch.setattr(metadata, "metadata", fake_metadata)

    results = check_licenses.check_packages(req)
    assert results[0]["license"] == "Unknown"
    assert results[0]["status"] == "UNKNOWN"
    assert results[1]["status"] == "UNKNOWN"


def test_format_markdown_report_lists_flagged_packages() -> None:
    report = check_licenses.format_markdown_report(
        [
            {"package": "flask", "version": "3.1.0", "license": "BSD-3-Clause", "status": "OK"},
            {"package": "copyleft-lib", "version": "1.0.0", "license": "GPL-3.0", "status": "COPYLEFT"},
        ]
    )
    assert "| `flask` | 3.1.0 | BSD-3-Clause | OK |" in report
    assert "**Flagged packages:** copyleft-lib (COPYLEFT)" in report
