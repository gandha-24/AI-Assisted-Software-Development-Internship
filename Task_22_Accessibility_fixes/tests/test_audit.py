"""Tests for audit_static.py against site/before."""

from pathlib import Path

from audit_static import audit_site, contrast_ratio


def test_contrast_ratio_checks() -> None:
    assert contrast_ratio("#000000", "#ffffff") > 20.0
    assert contrast_ratio("#9aa0a6", "#ffffff") < 4.5


def test_before_site_reports_seeded_issues() -> None:
    findings = audit_site(Path("site/before"))
    assert len(findings) == 12


def test_after_site_has_zero_static_issues() -> None:
    findings = audit_site(Path("site/after"))
    assert findings == []
