from __future__ import annotations

import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from aidb.extractors.pdf import PdfExtractionUnavailable, extract_pdf


class PdfExtractorTest(unittest.TestCase):
    def test_requires_an_installed_extractor(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            paper = Path(temp) / "paper.pdf"
            paper.write_bytes(b"%PDF-placeholder")
            with patch.dict("sys.modules", {"pypdf": None}), self.assertRaises(PdfExtractionUnavailable):
                extract_pdf(paper, executable="")

    def test_uses_pypdf_when_poppler_is_unavailable(self) -> None:
        pages = [Mock(), Mock()]
        for number, page in enumerate(pages, start=1):
            page.extract_text.return_value = "\n\n".join(
                [f"Page {number} describes experimental evidence. " * 10] * 2
            )
        module = Mock()
        module.PdfReader.return_value.pages = pages
        with patch.dict("sys.modules", {"pypdf": module}):
            document = extract_pdf("paper.pdf", executable="")
        self.assertEqual(document.source_format, "pdf")
        self.assertTrue(any(block.locator.startswith("pdf:page=2") for block in document.blocks))
        for page in pages:
            page.extract_text.assert_called_once_with(extraction_mode="layout")

    def test_creates_page_anchored_blocks(self) -> None:
        text = (
            ("First page describes the method and experimental design in enough detail. " * 12)
            + "\n\n"
            + ("A second paragraph reports baseline comparisons and limitations. " * 12)
            + "\f"
            + ("Second page contains ablations and a reproducibility discussion. " * 12)
        )

        def runner(*args, **kwargs):
            return subprocess.CompletedProcess(args[0], 0, stdout=text, stderr="")

        with tempfile.TemporaryDirectory() as temp:
            paper = Path(temp) / "paper.pdf"
            paper.write_bytes(b"%PDF-placeholder")
            document = extract_pdf(
                paper,
                executable="pdftotext-test",
                runner=runner,
                min_chars=100,
            )
        self.assertEqual(document.source_format, "pdf")
        self.assertTrue(any(block.locator.startswith("pdf:page=2") for block in document.blocks))


if __name__ == "__main__":
    unittest.main()
