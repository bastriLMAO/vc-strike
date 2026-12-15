import pathlib
import unittest


ROOT = pathlib.Path(__file__).resolve().parents[1]


class RepositoryHygieneTests(unittest.TestCase):
    def test_runtime_state_is_not_committed(self):
        for name in ("vc-strike-accounts.json", "vc-strike-ui.json"):
            self.assertFalse(
                (ROOT / name).exists(),
                "%s may contain credentials, targets, or local paths" % name,
            )

    def test_synthetic_examples_are_present(self):
        accounts = (ROOT / "vc-strike-accounts.example.json").read_text(
            encoding="utf-8"
        )
        ui_state = (ROOT / "vc-strike-ui.example.json").read_text(
            encoding="utf-8"
        )
        self.assertIn("example.invalid", accounts)
        self.assertIn("192.0.2.10", accounts)
        self.assertIn("REPLACE_WITH_UNIQUE_ASSESSMENT_PASSWORD", accounts)
        self.assertIn("192.0.2.10", ui_state)
        self.assertNotIn(r"C:\Users\", ui_state)

    def test_tests_and_screenshot_tool_use_readable_english_source(self):
        cjk = __import__("re").compile(r"[\u3400-\u9fff]")
        paths = list((ROOT / "tests").glob("*.py")) + [ROOT / "tools_ui_shots.py"]
        failures = []
        for path in paths:
            for number, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), start=1
            ):
                if cjk.search(line):
                    failures.append(f"{path.relative_to(ROOT)}:{number}")
        self.assertEqual(
            failures,
            [],
            "Literal CJK text remains in English-maintained source: "
            + ", ".join(failures),
        )

    def test_required_legal_files_are_present(self):
        for name in ("LICENSE", "NOTICE.md", "SECURITY.md"):
            self.assertTrue((ROOT / name).is_file(), name)

    def test_readme_uses_accurate_licence_description(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("custom terms", readme)
        self.assertIn("not the unmodified MIT Licence", readme)
        self.assertIn("community fork", readme)
        self.assertIn("NOTICE.md", readme)


if __name__ == "__main__":
    unittest.main()
