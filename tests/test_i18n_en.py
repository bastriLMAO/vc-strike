import unittest

from vcstrike.i18n_en import tr


class EnglishLocalizationTests(unittest.TestCase):
    def test_tab_labels(self):
        # Unicode escapes preserve a Simplified Chinese localization fixture
        # while keeping the source file itself readable in English.
        source = " \u2460 \u76ee\u6807\u4e0e\u6307\u7eb9 "
        self.assertEqual(tr(source), " 1 Targets & Discovery ")

    def test_dynamic_values_are_preserved(self):
        source = "[+] \u5f53\u524d\u76ee\u6807 \u2192 10.20.30.40"
        translated = tr(source)
        self.assertIn("Current target", translated)
        self.assertIn("10.20.30.40", translated)

    def test_commands_and_identifiers_are_preserved(self):
        source = (
            "\u6267\u884c\u5e76\u53d6\u56de\u8f93\u51fa"
            "\uff08VAMI\uff09: cat /etc/vmware-release"
        )
        translated = tr(source)
        self.assertIn("Run and retrieve output", translated)
        self.assertIn("cat /etc/vmware-release", translated)

    def test_english_passes_through(self):
        self.assertEqual(tr("CVE-2026-59310"), "CVE-2026-59310")


if __name__ == "__main__":
    unittest.main()
