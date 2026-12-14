#!/usr/bin/env python3
"""Validate catalog, localized READMEs, assets, and the installable skill package.

Run from anywhere:  python scripts/validate.py
The same command runs in .github/workflows/validate.yml on every pull request.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "anything-skill"
CATALOG_PATH = SKILL_DIR / "catalog.json"
SKILL_PATH = SKILL_DIR / "SKILL.md"
LICENSE_PATH = ROOT / "LICENSE"
README_PATHS = [ROOT / "README.md", *sorted((ROOT / "docs").glob("README.*.md"))]
EXPECTED_LANGS = ("zh", "ja", "ko", "es", "fr", "de")
EXPECTED_SKILL_FILES = {"SKILL.md", "catalog.json", "LICENSE"}
ROW_RE = re.compile(
    r"^\| (\d+) \| \[([^\]]+)\]\(([^)]+)\) \| ([\d,]+) \| ([^|]+?) \| ([^|]+?) \| (.+?) \|$"
)
REPO_RE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")

errors: list[str] = []


def check(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def read_text(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def validate_frontmatter() -> None:
    text = read_text(SKILL_PATH).replace("\r\n", "\n")
    check(text.startswith("---\n"), "SKILL.md must start with YAML frontmatter")
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        errors.append("SKILL.md frontmatter must be closed with '---'")
        return

    frontmatter = parts[1]
    data: object = None
    try:
        import yaml  # type: ignore[import-not-found]
    except ImportError:
        data = {}
        for line in frontmatter.splitlines():
            if not line.strip():
                continue
            match = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", line)
            if not match:
                errors.append(f"SKILL.md frontmatter line is not valid YAML: {line!r}")
                continue
            key, value = match.groups()
            if value and value[0] not in "\"'":
                check(": " not in value, f"SKILL.md frontmatter '{key}' contains an unquoted ': '")
            data[key] = value.strip("\"'")
    else:
        try:
            data = yaml.safe_load(frontmatter)
        except Exception as exc:
            errors.append(f"SKILL.md frontmatter does not parse as YAML: {exc}")
            return

    check(isinstance(data, dict), "SKILL.md frontmatter must be a mapping")
    if not isinstance(data, dict):
        return
    check(data.get("name") == "anything-skill", "SKILL.md frontmatter name must be 'anything-skill'")
    description = data.get("description")
    check(
        isinstance(description, str) and len(description.strip()) > 50,
        "SKILL.md frontmatter description must be a non-empty string",
    )


def validate_catalog():
    try:
        data = json.loads(read_text(CATALOG_PATH))
    except json.JSONDecodeError as exc:
        errors.append(f"catalog.json is invalid JSON: {exc}")
        return None

    check(data.get("schema_version") == "1.0", "catalog.schema_version must be '1.0'")
    check(data.get("name") == "anything-skill", "catalog.name must be 'anything-skill'")
    snapshot = data.get("snapshot_at", "")
    check(bool(DATE_RE.fullmatch(snapshot)), "catalog.snapshot_at must be an ISO date")

    entries = data.get("entries")
    check(isinstance(entries, list) and bool(entries), "catalog.entries must be a non-empty list")
    if not isinstance(entries, list) or not entries:
        return data

    required = {"repo", "stars", "form", "category", "intents", "summary"}
    for index, entry in enumerate(entries, 1):
        label = f"catalog entry #{index}"
        check(required <= set(entry), f"{label} is missing fields: {sorted(required - set(entry))}")
        if not required <= set(entry):
            continue
        check(bool(REPO_RE.fullmatch(entry["repo"])), f"{label} has an invalid repo name")
        check(isinstance(entry["stars"], int) and entry["stars"] >= 0, f"{label} has invalid stars")
        check(bool(str(entry["form"]).strip()), f"{label} has an empty form")
        check(bool(str(entry["category"]).strip()), f"{label} has an empty category")
        check(
            isinstance(entry["intents"], list)
            and bool(entry["intents"])
            and all(isinstance(value, str) and value.strip() for value in entry["intents"]),
            f"{label} must have a non-empty list of intents",
        )
        check(
            isinstance(entry["summary"], str) and bool(entry["summary"].strip()),
            f"{label} has an empty summary",
        )

    repos = [entry.get("repo") for entry in entries]
    check(len(repos) == len(set(repos)), "catalog contains duplicate repositories")
    expected_order = sorted(entries, key=lambda entry: (-entry["stars"], entry["repo"]))
    check(entries == expected_order, "catalog.entries must be sorted by stars descending, then repo")

    return data


def main_table_rows(text: str, context: str) -> list[str]:
    lines = text.split("\n")
    header = next(
        (index for index, line in enumerate(lines) if re.match(r"^\|\s*#\s*\|", line.strip())),
        None,
    )
    if header is None:
        errors.append(f"{context}: missing skill table header")
        return []
    separator = header + 1
    if separator >= len(lines) or "---" not in lines[separator]:
        errors.append(f"{context}: skill table separator is missing")
        return []
    rows: list[str] = []
    index = separator + 1
    while index < len(lines) and lines[index].strip().startswith("|"):
        rows.append(lines[index].strip())
        index += 1
    return rows


def check_local_references(path: Path, text: str) -> None:
    markdown = re.findall(r"\]\((?!https?://|mailto:|#)([^)]+)\)", text)
    html = re.findall(r'(?:href|src)="(?!https?://|#)([^"]+)"', text)
    for reference in markdown + html:
        relative = reference.split("#", 1)[0].split("?", 1)[0]
        if relative and not (path.parent / relative).exists():
            errors.append(f"{path.relative_to(ROOT)}: broken local reference {reference!r}")


def validate_readmes(data) -> None:
    entries = data.get("entries", []) if data else []
    snapshot = data.get("snapshot_at", "") if data else ""
    check(len(README_PATHS) == 7, "expected exactly seven README files")
    check(
        all((ROOT / "docs" / f"README.{lang}.md").exists() for lang in EXPECTED_LANGS),
        "one or more localized READMEs are missing",
    )

    for path in README_PATHS:
        context = str(path.relative_to(ROOT))
        if not path.exists():
            errors.append(f"{context}: file is missing")
            continue
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        check(
            raw.count(b"\r\n") == raw.count(b"\n"),
            f"{context}: README must use CRLF line endings",
        )

        dates = set(DATE_RE.findall(text))
        check(snapshot in dates, f"{context}: snapshot date {snapshot} is missing")
        check(dates <= {snapshot}, f"{context}: stale dates found: {sorted(dates - {snapshot})}")

        check(
            text.count("npx skills add justjavac/anything-skill") == 2,
            f"{context}: expected two install commands (details block and install section)",
        )

        if path == ROOT / "README.md":
            for lang in EXPECTED_LANGS:
                check(f"docs/README.{lang}.md" in text, f"{context}: missing {lang} language link")
        else:
            check("../README.md" in text, f"{context}: missing English README link")
            for lang in EXPECTED_LANGS:
                if f"README.{lang}.md" != path.name:
                    check(f"README.{lang}.md" in text, f"{context}: missing {lang} language link")

        rows = main_table_rows(text, context)
        check(len(rows) == len(entries), f"{context}: expected {len(entries)} rows, found {len(rows)}")
        for index, (row, entry) in enumerate(zip(rows, entries), 1):
            match = ROW_RE.match(row)
            if not match:
                errors.append(f"{context}: malformed table row {index}: {row[:100]}")
                continue
            rank, label, url, stars, form, category, summary = match.groups()
            check(int(rank) == index, f"{context}: row {index} has rank {rank}")
            check(label == entry["repo"], f"{context}: row {index} repo {label} != {entry['repo']}")
            check(
                url == f"https://github.com/{entry['repo']}",
                f"{context}: row {index} has an unexpected URL {url}",
            )
            check(
                int(stars.replace(",", "")) == entry["stars"],
                f"{context}: row {index} stars do not match catalog",
            )
            check(
                all(cell.strip() for cell in (form, category, summary)),
                f"{context}: row {index} has an empty cell",
            )

        check_local_references(path, text)


def validate_skill_package(data) -> None:
    actual = sorted(path.name for path in SKILL_DIR.iterdir())
    check(
        actual == sorted(EXPECTED_SKILL_FILES),
        f"skill directory must contain only {sorted(EXPECTED_SKILL_FILES)}, found {actual}",
    )
    check(
        CATALOG_PATH.read_bytes() == (SKILL_DIR / "catalog.json").read_bytes(),
        "installed catalog.json must be the repository catalog",
    )
    check(
        LICENSE_PATH.read_bytes() == (SKILL_DIR / "LICENSE").read_bytes(),
        "installed LICENSE must match the root LICENSE",
    )

    skill_text = read_text(SKILL_PATH).replace("\r\n", "\n")
    catalog_repos = {entry["repo"] for entry in (data.get("entries", []) if data else [])}
    mentioned = {
        value for value in re.findall(r"`([^`]+)`", skill_text) if REPO_RE.fullmatch(value)
    }
    unknown = mentioned - catalog_repos
    check(not unknown, f"SKILL.md references repositories missing from catalog: {sorted(unknown)}")


def validate_assets() -> None:
    assets = sorted((ROOT / "assets").glob("*.svg"))
    check(len(assets) == 7, f"expected seven localized banner SVGs, found {len(assets)}")
    for path in assets:
        try:
            ElementTree.parse(path)
        except ElementTree.ParseError as exc:
            errors.append(f"{path.relative_to(ROOT)}: invalid SVG XML: {exc}")


def validate_guides() -> None:
    agents = read_text(ROOT / "AGENTS.md")
    check("python scripts/validate.py" in agents, "AGENTS.md must document the validation command")
    check(
        ".github/workflows/validate.yml" in agents,
        "AGENTS.md must document the validation workflow",
    )


def main() -> int:
    data = validate_catalog()
    validate_frontmatter()
    validate_readmes(data)
    validate_skill_package(data)
    validate_assets()
    validate_guides()

    if errors:
        print(f"FAILED: {len(errors)} validation error(s)")
        for error in errors:
            print(f"  - {error}")
        return 1

    entries = data["entries"] if data else []
    print(
        f"OK: {len(entries)} catalog entries, {len(README_PATHS)} READMEs, "
        f"{len(list((ROOT / 'assets').glob('*.svg')))} SVGs, installable skill package"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
