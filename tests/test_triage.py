import tempfile
import unittest
from pathlib import Path
from pypdf import PdfWriter
from triage import extract_pdf_data, to_markdown


class TestDocTriage(unittest.TestCase):
    def test_extract_pdf_data_blank_pdf(self):
        with tempfile.TemporaryDirectory() as tmp_dir:
            pdf_path = Path(tmp_dir) / "sample.pdf"
            writer = PdfWriter()
            writer.add_blank_page(width=200, height=200)
            with pdf_path.open("wb") as f:
                writer.write(f)

            result = extract_pdf_data(pdf_path)

            self.assertEqual(result["file_name"], "sample.pdf")
            self.assertEqual(result["total_pages"], 1)
            self.assertEqual(result["detected_dates"], [])
            self.assertEqual(result["detected_amounts"], [])

    def test_to_markdown_formatting(self):
        sample_data = {
            "file_name": "contract.pdf",
            "total_pages": 3,
            "total_characters": 1250,
            "detected_dates": ["15/01/2026", "30/12/2026"],
            "detected_amounts": ["R$ 4.500,00"],
            "preview": "Sample contract clause text.",
        }

        report = to_markdown(sample_data)

        self.assertIn("# Document Triage Report: contract.pdf", report)
        self.assertIn("**Total Pages:** 3", report)
        self.assertIn("15/01/2026, 30/12/2026", report)
        self.assertIn("R$ 4.500,00", report)


if __name__ == "__main__":
    unittest.main()

