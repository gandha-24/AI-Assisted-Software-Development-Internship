"""Check installed package licences for requirements in requirements.txt."""

import argparse
from importlib import metadata
from pathlib import Path
import re

COPYLEFT_PATTERN = re.compile(r"(AGPL|LGPL|GPL|General Public License)", re.IGNORECASE)


def parse_requirements(requirements_path: Path) -> list[str]:
    """Parse package names from a requirements.txt file.

    Args:
        requirements_path: Path to the requirements file.

    Returns:
        List of normalized package names.
    """
    if not requirements_path.exists():
        return []

    packages: list[str] = []
    for raw_line in requirements_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.split("#", 1)[0].strip()
        if not line or line.startswith("-"):
            continue
        # Strip extras and environment markers/version specifiers.
        name = re.split(r"[<>=!~;\[\s]", line, maxsplit=1)[0].strip()
        if name:
            packages.append(name)
    return packages


def extract_license_name(meta: metadata.PackageMetadata) -> str:
    """Extract the most specific licence label from package metadata."""
    expr = (meta.get("License-Expression") or "").strip()
    if expr and expr.upper() != "UNKNOWN":
        return expr

    raw_license = (meta.get("License") or "").strip()
    if raw_license and raw_license.upper() != "UNKNOWN":
        first_line = raw_license.splitlines()[0].strip()
        if first_line and len(first_line) <= 80:
            return first_line

    classifiers = meta.get_all("Classifier") or []
    license_classifiers = [
        c.split("::")[-1].strip()
        for c in classifiers
        if c.startswith("License ::")
    ]
    if license_classifiers:
        return ", ".join(dict.fromkeys(license_classifiers))

    return "Unknown"


def classify_risk(license_name: str) -> str:
    """Classify licence risk as OK, COPYLEFT, or UNKNOWN."""
    if COPYLEFT_PATTERN.search(license_name):
        return "COPYLEFT"
    if license_name == "Unknown" or "Not Installed" in license_name:
        return "UNKNOWN"
    return "OK"


def check_packages(requirements_path: Path) -> list[dict[str, str]]:
    """Inspect installed metadata for every package in requirements.txt."""
    results: list[dict[str, str]] = []
    for package_name in parse_requirements(requirements_path):
        try:
            meta = metadata.metadata(package_name)
            version = meta.get("Version") or "Unknown"
            license_name = extract_license_name(meta)
        except metadata.PackageNotFoundError:
            version = "-"
            license_name = "Not Installed (Unknown)"

        status = classify_risk(license_name)
        results.append(
            {
                "package": package_name,
                "version": version,
                "license": license_name,
                "status": status,
            }
        )
    return results


def format_markdown_report(results: list[dict[str, str]]) -> str:
    """Format licence scan results as a Markdown report."""
    lines = [
        "# Dependency Licence Check Report",
        "",
        "| Package | Version | Licence | Flag |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for row in results:
        lines.append(
            f"| `{row['package']}` | {row['version']} | {row['license']} | {row['status']} |"
        )

    flagged = [r for r in results if r["status"] != "OK"]
    lines.append("")
    if flagged:
        names = ", ".join(f"{r['package']} ({r['status']})" for r in flagged)
        lines.append(f"**Flagged packages:** {names}")
    else:
        lines.append("**Summary:** All scanned packages use non-copyleft, known licences.")
    return "\n".join(lines)


def main() -> int:
    """CLI entry point for scanning requirements.txt licences."""
    parser = argparse.ArgumentParser(description="Check licences of packages in requirements.txt.")
    parser.add_argument(
        "requirements",
        nargs="?",
        default=str(Path(__file__).resolve().parent.parent / "requirements.txt"),
        help="Path to requirements.txt",
    )
    args = parser.parse_args()

    results = check_packages(Path(args.requirements))
    print(format_markdown_report(results))
    has_flags = any(r["status"] != "OK" for r in results)
    return 1 if has_flags else 0


if __name__ == "__main__":
    raise SystemExit(main())
