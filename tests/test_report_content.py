"""Required-report-content checks reject missing or empty deliverables."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts.day17_final_qa import REPORT_TERMS, validate_report_content  # noqa: E402


class ReportContentTests(unittest.TestCase):
    def test_required_report_content_passes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); report = root / "report"; report.mkdir()
            for name, terms in REPORT_TERMS.items():
                (report / name).write_text(" ".join(terms), encoding="utf-8")
            self.assertEqual(validate_report_content(root), [])

    def test_missing_required_report_content_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp); report = root / "report"; report.mkdir()
            for name in REPORT_TERMS:
                (report / name).write_text("", encoding="utf-8")
            errors = validate_report_content(root)
            self.assertEqual(len(errors), len(REPORT_TERMS))
            self.assertTrue(any("thiếu nội dung" in e for e in errors))

    def test_missing_report_file_fails(self):
        with tempfile.TemporaryDirectory() as temp:
            (Path(temp) / "report").mkdir()
            self.assertEqual(len(validate_report_content(Path(temp))), len(REPORT_TERMS))


if __name__ == "__main__":
    unittest.main()
