"""Checker controls use small fixtures, not assertions about repository prose."""

from pathlib import Path
import subprocess
import tempfile
import unittest

import check


class CheckerControls(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def audit(self):
        names = [path.relative_to(self.root).as_posix()
                 for path in self.root.rglob("*") if path.is_file()]
        return check.audit(self.root, names)

    def test_missing_file_is_rejected(self):
        self.write("README.md", "[missing](absent.md)\n")
        result = self.audit()
        self.assertEqual(result.local_links, 1)
        self.assertEqual(len(result.errors), 1)
        self.assertIn("missing or excluded local target", result.errors[0])

    def test_invalid_anchor_is_rejected(self):
        self.write("README.md", "[target](guide.md#missing)\n")
        self.write("guide.md", "# Actual heading\n")
        self.assertIn("missing heading anchor", self.audit().errors[0])

    def test_directory_readme_and_encoded_targets(self):
        self.write("README.md", "[guide](guide/#valid-heading)\n[space](a%20b.md)\n")
        self.write("guide/README.md", "# Valid heading\n")
        self.write("a b.md", "A document.\n")
        result = self.audit()
        self.assertEqual(result.errors, [])
        self.assertEqual(result.local_links, 2)

    def test_repeated_headings_and_explicit_slug_collisions(self):
        self.write("README.md", "# Topic\n# Topic\n# Topic-1\n"
                   "[one](#topic) [two](#topic-1) [three](#topic-1-1)\n")
        self.assertEqual(self.audit().errors, [])
        self.assertEqual(check.heading_anchors("# Topic\n# Topic\n# Topic-1\n"),
                         {"topic", "topic-1", "topic-1-1"})

    def test_code_samples_and_external_links_are_excluded(self):
        self.write("README.md", "```md\n[absent](missing.md)\n# Fake heading\n```\n"
                   "~~~text\n[absent](missing.md)\n~~~\n"
                   "`[absent](missing.md)` and ``literal ` [absent](missing.md)``\n"
                   "`multiline\n[absent](missing.md)`\n"
                   "[web](https://example.invalid/page#unknown)\n"
                   "[mail](mailto:person@example.invalid)\n"
                   "[web](//example.invalid/page)\n# Real heading\n[real](#real-heading)\n")
        result = self.audit()
        self.assertEqual(result.errors, [])
        self.assertEqual(result.local_links, 1)
        self.assertEqual(check.heading_anchors("```md\n# Fake\n```\n# Real\n"), {"real"})
        self.assertEqual(check.heading_anchors("`literal\n# Fake\n`\n# Real\n"), {"real"})

    def test_escape_outside_repository_is_rejected(self):
        self.write("README.md", "[escape](../elsewhere.md)\n")
        self.assertIn("escapes repository", self.audit().errors[0])

    def test_symlink_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "private.md"
            target.write_text("# Outside\n", encoding="utf-8")
            self.write("README.md", "[escape](outside.md)\n")
            (self.root / "outside.md").symlink_to(target)
            errors = self.audit().errors
            self.assertTrue(any("symbolic links in repository paths" in error for error in errors))
            self.assertTrue(any("symbolic links in local targets" in error for error in errors))

    def test_symlink_cannot_include_an_excluded_target(self):
        self.write("README.md", "[excluded](ignored.md)\n")
        self.write("ignored.md", "# Local only\n")
        (self.root / "alias.md").symlink_to("ignored.md")
        result = check.audit(self.root, ["README.md", "alias.md"])
        self.assertTrue(any("symbolic links in repository paths" in error for error in result.errors))
        self.assertTrue(any("missing or excluded local target" in error for error in result.errors))

    def test_symlink_directory_components_are_rejected(self):
        self.write("README.md", "[alias](alias/guide.md)\n")
        self.write("real/guide.md", "# Guide\n")
        (self.root / "alias").symlink_to("real", target_is_directory=True)
        result = check.audit(self.root, ["README.md", "real/guide.md", "alias/guide.md"])
        self.assertTrue(any("symbolic links in repository paths" in error for error in result.errors))
        self.assertTrue(any("symbolic links in local targets" in error for error in result.errors))

    def test_directory_readme_symlink_is_rejected(self):
        self.write("README.md", "[guide](guide/)\n")
        target = self.write("real.md", "# Guide\n")
        (self.root / "guide").mkdir()
        (self.root / "guide/README.md").symlink_to(target)
        result = check.audit(self.root, ["README.md", "real.md"])
        self.assertTrue(any("symbolic links in directory README targets" in error
                            for error in result.errors))

    def test_existing_but_excluded_file_is_rejected(self):
        self.write("README.md", "[excluded](ignored.md)\n")
        self.write("ignored.md", "# Local only\n")
        result = check.audit(self.root, ["README.md"])
        self.assertIn("missing or excluded local target", result.errors[0])

    def test_unsupported_local_destination_is_reported(self):
        self.write("README.md", '[title](guide.md "title")\n')
        self.write("guide.md", "# Guide\n")
        self.assertIn("unsupported local link syntax", self.audit().errors[0])

    def test_valid_minimal_skill(self):
        self.write("skills/sample-skill/SKILL.md", "---\nname: sample-skill\n"
                   "description: Evaluate a bounded task using available evidence.\n---\n# Use\n")
        result = self.audit()
        self.assertEqual(result.skills, 1)
        self.assertEqual(result.errors, [])

    def test_malformed_skill_metadata_is_rejected(self):
        path = self.root / "skills/sample/SKILL.md"
        cases = {
            "missing opening": "name: sample\ndescription: A skill\n---\n",
            "missing closing": "---\nname: sample\ndescription: A skill\n",
            "duplicate": "---\nname: sample\nname: sample\ndescription: A skill\n---\n",
            "extra field": "---\nname: sample\ndescription: A skill\nlicense: MIT\n---\n",
            "multiline": "---\nname: sample\ndescription: |\n  A skill\n---\n",
            "missing description": "---\nname: sample\n---\n",
            "empty description": '---\nname: sample\ndescription: " "\n---\n',
            "overlong description": "---\nname: sample\ndescription: " + "x" * 1025 + "\n---\n",
            "padded overlong description": '---\nname: sample\ndescription: "' + "x" * 1024 + ' "\n---\n',
            "non-string": "---\nname: sample\ndescription: true\n---\n",
            "invalid YAML": "---\nname: sample\ndescription: Task: assess\n---\n",
        }
        for name, text in cases.items():
            with self.subTest(case=name):
                self.assertTrue(check.skill_errors(path, text))

    def test_invalid_skill_names_are_rejected(self):
        for name in ("UPPER", "a--b", "-start", "end-", "under_score", "x" * 65):
            with self.subTest(name=name):
                text = f'---\nname: "{name}"\ndescription: A skill\n---\n'
                errors = check.skill_errors(self.root / name / "SKILL.md", text)
                self.assertTrue(any("skill name must be" in error for error in errors))
        errors = check.skill_errors(self.root / "expected/SKILL.md",
                                    "---\nname: different\ndescription: A skill\n---\n")
        self.assertTrue(any("must match its folder" in error for error in errors))

    def test_bare_yaml_types_are_rejected(self):
        path = self.root / "sample/SKILL.md"
        for value in ("0xFF", "0o77", ".5", "+.5", " true ", " NULL ", " OFF "):
            with self.subTest(value=value):
                errors = check.skill_errors(path,
                                            f"---\nname: sample\ndescription: {value}\n---\n")
                self.assertTrue(any("invalid description" in error for error in errors))

    def test_quoted_strings_preserve_content_and_support_digit_names(self):
        text = "---\nname: '123'\ndescription:  \" true \"  \n---\n"
        self.assertEqual(check.skill_errors(self.root / "123/SKILL.md", text), [])
        self.assertEqual(check.scalar('  " true "  '), " true ")
        self.assertEqual(check.scalar("  'It''s quoted'  "), "It's quoted")
        self.assertEqual(check.scalar("  A plain string  "), "A plain string")

    def test_git_inventory_excludes_ignored_and_internal_files(self):
        subprocess.run(["git", "init", "--quiet"], cwd=self.root, timeout=15, check=True)
        self.write(".gitignore", "ignored/\n")
        self.write("tracked.md", "# Tracked\n")
        self.write("untracked.md", "# Untracked\n")
        self.write("ignored/unpublished.md", "[broken](nothing.md)\n")
        subprocess.run(["git", "add", "tracked.md"], cwd=self.root, timeout=15, check=True)
        self.assertEqual(check.repository_files(self.root),
                         [".gitignore", "tracked.md", "untracked.md"])

    def test_child_runner_rejects_zero_discovered_tests(self):
        result = subprocess.run(check.suite_command("."), cwd=self.root,
                                capture_output=True, text=True, timeout=60, check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("discovery selected zero tests", result.stderr)

    def test_child_runner_propagates_assertion_failures(self):
        self.write("test_defect.py", "import unittest\n\n"
                   "class Defect(unittest.TestCase):\n"
                   "    def test_detected(self):\n"
                   "        self.assertEqual(1, 2, 'deliberate control failure')\n")
        result = subprocess.run(check.suite_command("."), cwd=self.root,
                                capture_output=True, text=True, timeout=60, check=False)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Ran 1 test", result.stderr)
        self.assertIn("AssertionError", result.stderr)
        self.assertIn("FAILED (failures=1)", result.stderr)


if __name__ == "__main__":
    unittest.main()
