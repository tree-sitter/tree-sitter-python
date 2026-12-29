from unittest import TestCase

from tree_sitter import Language, Parser
import tree_sitter_python


class TestLanguage(TestCase):
    def test_can_load_grammar(self):
        try:
            Parser(Language(tree_sitter_python.language()))
        except Exception:
            self.fail("Error loading Python grammar")

    def test_line_endings(self):
        parser = Parser(Language(tree_sitter_python.language()))
        for source in (
            b"pass\npass\n",
            b"x = 1  # comment\ny = 2\n",
            b"if True:\n    # comment\n    pass\npass\n",
            b"x = 1 + \\\n    2\n",
            b'x = "a\\\nb"\n',
        ):
            expected = parser.parse(source).root_node
            self.assertFalse(expected.has_error, source)
            for ending in (b"\r", b"\r\n"):
                with self.subTest(source=source, ending=ending):
                    actual = parser.parse(source.replace(b"\n", ending)).root_node
                    self.assertFalse(actual.has_error, str(actual))
                    self.assertEqual(str(actual), str(expected))
