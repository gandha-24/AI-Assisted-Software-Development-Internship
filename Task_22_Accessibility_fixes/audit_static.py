"""Static HTML/CSS accessibility checker for Task 22 (complements manual/axe checks)."""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path


class _A11yHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.html_has_lang = False
        self.has_title = False
        self.in_title = False
        self.title_text = ""
        self.has_main = False
        self.headings: list[int] = []
        self.imgs_missing_alt = 0
        self.inputs_without_label: list[str] = []
        self.labels_for: set[str] = set()
        self.input_ids: list[tuple[str, str]] = []
        self.bad_links: list[str] = []
        self.in_a = False
        self.current_a_text = ""
        self.div_onclick_count = 0
        self.table_count = 0
        self.th_count = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "html" and (attr_map.get("lang") or "").strip():
            self.html_has_lang = True
        elif tag == "title":
            self.in_title = True
        elif tag == "main":
            self.has_main = True
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append(int(tag[1]))
        elif tag == "img" and "alt" not in attr_map:
            self.imgs_missing_alt += 1
        elif tag == "label" and attr_map.get("for"):
            self.labels_for.add(attr_map["for"] or "")
        elif tag == "input" and attr_map.get("type") not in ("hidden", "submit", "button"):
            self.input_ids.append((attr_map.get("id") or "", attr_map.get("name") or "input"))
        elif tag == "a":
            self.in_a = True
            self.current_a_text = ""
        elif tag == "div" and "onclick" in attr_map:
            self.div_onclick_count += 1
        elif tag == "table":
            self.table_count += 1
        elif tag == "th":
            self.th_count += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
            if self.title_text.strip():
                self.has_title = True
        elif tag == "a" and self.in_a:
            self.in_a = False
            if self.current_a_text.strip().lower() in {"click here", "here", "read more"}:
                self.bad_links.append(self.current_a_text.strip())

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text += data
        if self.in_a:
            self.current_a_text += data


def _relative_luminance(hex_color: str) -> float:
    h = hex_color.lstrip("#")
    r, g, b = (int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))
    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def contrast_ratio(hex1: str, hex2: str) -> float:
    """Compute WCAG contrast ratio between two #RRGGBB colors."""
    l1 = _relative_luminance(hex1)
    l2 = _relative_luminance(hex2)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def audit_site(site_dir: Path) -> list[str]:
    """Return a list of static accessibility findings for index.html + styles.css."""
    html_text = (site_dir / "index.html").read_text(encoding="utf-8")
    css_text = (site_dir / "styles.css").read_text(encoding="utf-8")

    parser = _A11yHTMLParser()
    parser.feed(html_text)

    findings: list[str] = []
    if not parser.html_has_lang:
        findings.append("html-has-lang: <html> missing non-empty lang attribute")
    if not parser.has_title:
        findings.append("document-title: missing non-empty <title>")
    if not parser.has_main:
        findings.append("landmark-one-main: missing <main> landmark")
    for prev, curr in zip(parser.headings, parser.headings[1:]):
        if curr - prev > 1:
            findings.append(f"heading-order: skipped from h{prev} to h{curr}")
    if parser.imgs_missing_alt:
        findings.append(f"image-alt: {parser.imgs_missing_alt} <img> missing alt attribute")
    for inp_id, inp_name in parser.input_ids:
        if not inp_id or inp_id not in parser.labels_for:
            findings.append(f"label: input '{inp_name}' missing matching <label for='...'>")
    if parser.bad_links:
        findings.append(f"link-name: non-descriptive link text {parser.bad_links}")
    if parser.div_onclick_count:
        findings.append(f"keyboard-operable: {parser.div_onclick_count} clickable <div> found")
    if parser.table_count and parser.th_count == 0:
        findings.append("table-headers: <table> has no <th> header cells")
    if re.search(r"outline\s*:\s*none", css_text) and ":focus-visible" not in css_text:
        findings.append("focus-visible: outline: none without :focus-visible replacement")

    muted = re.search(r"\.muted-note\s*\{[^}]*color:\s*(#[0-9a-fA-F]{6})", css_text)
    if muted and contrast_ratio(muted.group(1), "#ffffff") < 4.5:
        findings.append(f"color-contrast: .muted-note ({muted.group(1)} on #ffffff) < 4.5:1")

    btn = re.search(r"\.btn-primary\s*\{[^}]*background-color:\s*(#[0-9a-fA-F]{6})", css_text)
    if btn and contrast_ratio(btn.group(1), "#ffffff") < 4.5:
        findings.append(f"color-contrast: .btn-primary (#ffffff on {btn.group(1)}) < 4.5:1")

    return findings


def main(argv: list[str] | None = None) -> int:
    target = Path(argv[0]) if argv else Path("site/before")
    findings = audit_site(target)
    print(f"Static audit of {target}: {len(findings)} issue(s)")
    for item in findings:
        print(f" - {item}")
    return 0 if not findings else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
