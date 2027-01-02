"""Testes isolados do validador de SVG, sem Docker ou acesso à rede."""

import tempfile
import unittest
from pathlib import Path

from documentation import validate_svg


class SvgValidationTest(unittest.TestCase):
    def validate(self, inner):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.svg"
            path.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
                + inner + "</svg>",
                encoding="utf-8",
            )
            validate_svg(path)

    def test_local_fragments(self):
        self.validate('<style>.a{fill:url("#gradient");filter:URL( #shadow )}</style>'
                      '<path fill="url(#gradient)" style="stroke:url(\'#outline\')"/>'
                      '<use href="#shape"/>')

    def test_external_urls_in_css(self):
        for css in (
            '.a{fill:url(https://example.invalid/a.svg)}',
            '.a{fill:URL("//example.invalid/a.svg")}',
            ".a{fill:url('data:image/svg+xml;base64,AAAA')}",
            '.a{fill:url(relative.svg)}',
            '.a{fill:url()}',
        ):
            with self.subTest(css=css), self.assertRaises(ValueError):
                self.validate(f"<style>{css}</style>")

    def test_imports(self):
        for css in ('@import "https://example.invalid/a.css";',
                    "@IMPORT url(#local);", '@im/**/port "x.css";',
                    r'@\69mport "x.css";'):
            with self.subTest(css=css), self.assertRaises(ValueError):
                self.validate(f"<style>{css}</style>")

    def test_external_presentation_attributes(self):
        for markup in ('<path fill="url(https://example.invalid/a.svg)"/>',
                       '<path style="filter:URL(//example.invalid/a.svg)"/>',
                       '<path marker-end="url(relative.svg#marker)"/>',
                       '<use href="https://example.invalid/a.svg#shape"/>'):
            with self.subTest(markup=markup), self.assertRaises(ValueError):
                self.validate(markup)

    def test_active_elements_and_handlers(self):
        for markup in ('<script/>', '<foreignObject/>', '<path onclick="test()"/>'):
            with self.subTest(markup=markup), self.assertRaises(ValueError):
                self.validate(markup)


if __name__ == "__main__":
    unittest.main()
