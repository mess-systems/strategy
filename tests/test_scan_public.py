import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

from scripts import scan_public


class PublicationScan(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)

    def test_text_findings_report_location_without_values(self):
        file = self.root / "draft.md"
        file.write_text("Open decision\n" + "s." + "x" * 26 + "\n" + "C:\\" + "Users\\fiction")
        output = io.StringIO()
        with (patch.object(scan_public, "ROOT", self.root),
              patch.object(scan_public.subprocess, "check_output", return_value=b"draft.md\0"),
              redirect_stdout(output)):
            self.assertEqual(scan_public.main(), 1)
        self.assertEqual(output.getvalue().splitlines(),
                         ["draft.md:2: OpenBao token", "draft.md:3: home path"])

    def test_presentation_notes_links_and_properties(self):
        file = self.root / "draft.pptx"
        with ZipFile(file, "w") as deck:
            deck.writestr("notes.xml", "<notes><p><t>example.</t><t>lab</t></p><p>Next</p></notes>")
            deck.writestr("links.rels", '<link target="https://' + 'test:sample' + '@example.org"/>')
            deck.writestr("props.xml", "<author>test" + "@example.org</author>")
        results = set(scan_public.findings(file))
        self.assertIn(("notes.xml", "internal hostname"), results)
        self.assertIn(("links.rels", "URL credentials"), results)
        self.assertIn(("props.xml", "email"), results)

    def test_pdf_text_and_metadata(self):
        def extract(command, **kwargs):
            if command[0] == "pdftotext":
                return b"test." + b"internal"
            return b"dummy" + b"@example.org" if "-meta" in command else b""

        with patch.object(scan_public.subprocess, "check_output", side_effect=extract):
            self.assertCountEqual(scan_public.findings(self.root / "draft.pdf"),
                                  [("pdftotext", "internal hostname"), ("pdfinfo", "email")])

    def test_open_questions_are_safe_to_publish(self):
        file = self.root / "draft.md"
        file.write_text("Owner unknown. Target proposed. https://example.org/plan")
        self.assertEqual(list(scan_public.findings(file)), [])
