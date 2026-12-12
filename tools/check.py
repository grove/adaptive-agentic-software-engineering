#!/usr/bin/env python3
"""Offline repository checks for the deliberately small subset in tools/README.md."""

from __future__ import annotations

from dataclasses import dataclass, field
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]\n]*\]\(([^)\n]*)\)")
EXTERNAL = re.compile(r"^(?:[A-Za-z][A-Za-z0-9+.-]*:|//)")
HEADING = re.compile(r"^ {0,3}#{1,6}(?:[ \t]+(.*))?$")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
SUITE_RUNNER = """\
import sys
import unittest

suite = unittest.defaultTestLoader.discover(sys.argv[1], pattern="test_*.py")
if suite.countTestCases() == 0:
    print("ERROR: discovery selected zero tests: " + sys.argv[1], file=sys.stderr)
    raise SystemExit(1)
result = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(0 if result.wasSuccessful() else 1)
"""


@dataclass
class Report:
    markdown: int = 0
    local_links: int = 0
    skills: int = 0
    errors: list[str] = field(default_factory=list)


def mask(text: str) -> str:
    """Preserve positions and line numbers while excluding Markdown code."""
    return "".join("\n" if char == "\n" else " " for char in text)


def without_fences(text: str) -> str:
    result = []
    fence = None
    for line in text.splitlines(keepends=True):
        if fence:
            result.append(mask(line))
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) +
                            "{" + str(len(fence)) + r",}[ \t]*\n?", line):
                fence = None
            continue
        opening = re.match(r"^ {0,3}(`{3,}|~{3,})(.*)", line)
        if opening and not (opening[1][0] == "`" and "`" in opening[2]):
            fence = opening[1]
            result.append(mask(line))
        else:
            result.append(line)
    return "".join(result)


def without_code_spans(text: str) -> str:
    result = []
    cursor = 0
    search = 0
    while opening := re.search(r"`+", text[search:]):
        start = search + opening.start()
        end = search + opening.end()
        backslashes = len(text[:start]) - len(text[:start].rstrip("\\"))
        if backslashes % 2:
            search = end
            continue
        closing = re.search(r"(?<!`)" + re.escape(opening[0]) + r"(?!`)", text[end:])
        if not closing:
            search = end
            continue
        finish = end + closing.end()
        result.extend((text[cursor:start], mask(text[start:finish])))
        cursor = search = finish
    result.append(text[cursor:])
    return "".join(result)


def heading_anchors(text: str) -> set[str]:
    """GitHub-style slugs and collision suffixes for our plain ATX headings."""
    anchors: set[str] = set()
    for line in without_code_spans(without_fences(text)).splitlines():
        match = HEADING.fullmatch(line)
        if not match or not match[1]:
            continue
        title = re.sub(r"[ \t]+#+[ \t]*$", "", match[1]).strip()
        base = re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")
        if not base:
            continue
        candidate = base
        number = 0
        while candidate in anchors:
            number += 1
            candidate = f"{base}-{number}"
        anchors.add(candidate)
    return anchors


def scalar(value: str) -> str:
    """Read only the single-line YAML string forms documented for this repo."""
    value = value.strip()
    if value.startswith('"'):
        parsed = json.loads(value)
        if not isinstance(parsed, str) or "\n" in parsed or "\r" in parsed:
            raise ValueError("expected a single-line string")
        return parsed
    if value.startswith("'"):
        if not re.fullmatch(r"'(?:[^']|'')*'", value):
            raise ValueError("invalid single-quoted string")
        return value[1:-1].replace("''", "'")
    if (not re.match(r"[A-Za-z]", value) or
            re.search(r":(?:\s|$)|\s#", value) or
            value.lower() in {"null", "true", "false", "yes", "no", "on", "off", "y", "n"}):
        raise ValueError("plain strings must start with an ASCII letter and cannot be YAML booleans/null; otherwise quote the string")
    return value


def skill_errors(path: Path, text: str) -> list[str]:
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return ["skill frontmatter must start with --- on the first line"]
    try:
        end = lines.index("---", 1)
    except ValueError:
        return ["skill frontmatter has no closing ---"]
    values: dict[str, str] = {}
    errors = []
    for line in lines[1:end]:
        match = re.fullmatch(r"(name|description): (.+)", line)
        if not match:
            errors.append("frontmatter permits only name: and description: single-line strings")
            continue
        key, value = match.groups()
        if key in values:
            errors.append(f"duplicate frontmatter field: {key}")
            continue
        try:
            values[key] = scalar(value)
        except (ValueError, json.JSONDecodeError) as error:
            errors.append(f"invalid {key}: {error}")
    for required in ("name", "description"):
        if required not in values:
            errors.append(f"missing frontmatter field: {required}")
    if "name" in values:
        name = values["name"]
        if not 1 <= len(name) <= 64 or not NAME.fullmatch(name):
            errors.append("skill name must be 1–64 lowercase letters/digits with single internal hyphens")
        if name != path.parent.name:
            errors.append(f"skill name must match its folder: {path.parent.name}")
    if "description" in values:
        description = values["description"]
        if not 1 <= len(description) <= 1024 or not description.strip():
            errors.append("skill description must be nonblank and contain 1–1024 characters")
    return errors


def repository_files(root: Path) -> list[str]:
    result = subprocess.run(
        ["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
        cwd=root, capture_output=True, timeout=15, check=True,
    )
    return sorted(set(item.decode("utf-8") for item in result.stdout.split(b"\0") if item))


def uses_symlink(root: Path, path: Path) -> bool:
    """Check lexical components before resolving away a symlink's identity."""
    current = root
    for part in path.relative_to(root).parts:
        current = current / part
        if current.is_symlink():
            return True
    return False


def audit(root: Path, filenames: list[str]) -> Report:
    """Inspect supplied repository files; tests pass temporary fixture inventories."""
    root = root.resolve()
    report = Report()
    included: set[Path] = set()
    documents: dict[Path, str] = {}
    for filename in filenames:
        path = root / filename
        if Path(filename).is_absolute() or ".." in Path(filename).parts:
            report.errors.append(f"{filename}: repository path escapes the root")
            continue
        if uses_symlink(root, path):
            report.errors.append(f"{filename}: symbolic links in repository paths are unsupported")
            continue
        if not path.resolve().is_relative_to(root):
            report.errors.append(f"{filename}: repository path escapes the root")
            continue
        if not path.is_file():
            report.errors.append(f"{filename}: listed repository file is missing or is not a regular file")
            continue
        included.add(path.resolve())
        if path.suffix.lower() == ".md":
            report.markdown += 1
            try:
                documents[path] = path.read_text(encoding="utf-8")
            except (OSError, UnicodeError) as error:
                report.errors.append(f"{filename}: cannot read UTF-8 Markdown: {error}")

    anchors = {path.resolve(): heading_anchors(text) for path, text in documents.items()}
    for source, text in documents.items():
        label = source.relative_to(root).as_posix()
        if source.name == "SKILL.md":
            report.skills += 1
            report.errors.extend(f"{label}: {error}" for error in skill_errors(source, text))
        visible = without_code_spans(without_fences(text))
        for match in LINK.finditer(visible):
            raw = match[1].strip()
            if EXTERNAL.match(raw):
                continue
            report.local_links += 1
            where = f"{label}:{visible.count(chr(10), 0, match.start()) + 1}"
            if re.search(r"[\s()<>\\]", raw):
                report.errors.append(f"{where}: unsupported local link syntax: {raw!r}")
                continue
            parts = urlsplit(raw)
            local = unquote(parts.path)
            if parts.query or "\0" in local or "\\" in local or Path(local).is_absolute():
                report.errors.append(f"{where}: local link must use a relative path without query: {raw!r}")
                continue
            target = source.parent / local if local else source
            if uses_symlink(root, target):
                report.errors.append(f"{where}: symbolic links in local targets are unsupported: {raw!r}")
                continue
            target = target.resolve()
            if not target.is_relative_to(root):
                report.errors.append(f"{where}: local link escapes repository: {raw!r}")
                continue
            if target.is_dir():
                target = target / "README.md"
                if uses_symlink(root, target):
                    report.errors.append(f"{where}: symbolic links in directory README targets are unsupported: {raw!r}")
                    continue
                target = target.resolve()
            if not target.is_relative_to(root):
                report.errors.append(f"{where}: directory README escapes repository: {raw!r}")
                continue
            if target not in included or not target.is_file():
                report.errors.append(f"{where}: missing or excluded local target: {raw!r}")
                continue
            if parts.fragment:
                anchor = unquote(parts.fragment)
                if target not in anchors:
                    report.errors.append(f"{where}: fragment target is not readable Markdown: {raw!r}")
                elif anchor not in anchors[target]:
                    report.errors.append(f"{where}: missing heading anchor: {raw!r}")
    return report


def suite_command(directory: str) -> list[str]:
    return [sys.executable, "-B", "-c", SUITE_RUNNER, directory]


def run_suite(root: Path, directory: str) -> bool:
    print(f"\nRunning {directory} tests", flush=True)
    try:
        return subprocess.run(suite_command(directory), cwd=root,
                              timeout=60, check=False).returncode == 0
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"ERROR: {directory} test execution failed: {error}", file=sys.stderr)
        return False


def main() -> int:
    if sys.version_info < (3, 11):
        print("ERROR: Python 3.11 or newer is required", file=sys.stderr)
        return 1
    print(f"Python {sys.version.split()[0]}", flush=True)
    try:
        version = subprocess.run(["git", "--version"], cwd=ROOT, capture_output=True,
                                 text=True, timeout=15, check=True)
        print(version.stdout.strip(), flush=True)
        filenames = repository_files(ROOT)
        report = audit(ROOT, filenames)
    except (OSError, UnicodeError, subprocess.SubprocessError) as error:
        print(f"ERROR: cannot inspect repository: {error}", file=sys.stderr)
        return 1
    print(f"Checked {len(filenames)} files: {report.markdown} Markdown documents, "
          f"{report.local_links} local links, {report.skills} skill files.", flush=True)
    for error in report.errors:
        print(f"ERROR: {error}", file=sys.stderr)
    suites_ok = [run_suite(ROOT, "tools"), run_suite(ROOT, "examples/delivery"),
                 run_suite(ROOT, "examples/empirical-decision")]
    if report.errors or not all(suites_ok):
        print("\nRepository checks FAILED.", flush=True)
        return 1
    print("\nRepository checks passed within the documented coverage limits.", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
