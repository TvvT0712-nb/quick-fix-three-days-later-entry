import pathlib
import tempfile
import unittest

LINE = (
    "Great news — day 3 of the five-minute CSS tweak: the website is now a "
    "command-line tool. Loads instantly, and the misaligned button has "
    "nowhere left to hide. ✅"
)


class TestEntry(unittest.TestCase):
    def test_line_meets_gate(self):
        self.assertTrue(1 <= len(LINE) <= 280)
        self.assertTrue(LINE.strip())
        self.assertNotIn("\n", LINE)
        LINE.encode("utf-8")

    def test_line_hits_brief(self):
        self.assertIn("day 3", LINE)
        self.assertIn("five-minute", LINE)

    def test_main_writes_entry(self):
        import importlib.util

        spec = importlib.util.spec_from_file_location("entry_main", "main.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        self.assertEqual(module.OUTPUT_PATH, "/output/entry.txt")
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp) / "nested" / "entry.txt"
            module.write_entry(str(out))
            text = out.read_text(encoding="utf-8")
            self.assertEqual(text, LINE)
            self.assertTrue(1 <= len(text) <= 280)


if __name__ == "__main__":
    unittest.main()
