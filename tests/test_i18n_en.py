import unittest

from vcstrike.i18n_en import tr


class EnglishLocalizationTests(unittest.TestCase):
    def test_tab_labels(self):
        self.assertEqual(tr(" ① 目标与指纹 "), " 1 Targets & Discovery ")

    def test_dynamic_values_are_preserved(self):
        source = "[+] 当前目标 → 10.20.30.40"
        translated = tr(source)
        self.assertIn("Current target", translated)
        self.assertIn("10.20.30.40", translated)

    def test_commands_and_identifiers_are_preserved(self):
        source = "执行并取回输出（VAMI）: cat /etc/vmware-release"
        translated = tr(source)
        self.assertIn("Run and retrieve output", translated)
        self.assertIn("cat /etc/vmware-release", translated)

    def test_english_passes_through(self):
        self.assertEqual(tr("CVE-2026-59310"), "CVE-2026-59310")


if __name__ == "__main__":
    unittest.main()
