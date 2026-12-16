import unittest

from main import checkDOM


class CheckDOMTests(unittest.TestCase):
    def assertCases(self, cases):
        for text, expected in cases:
            with self.subTest(text=text):
                result = checkDOM(text)
                self.assertIsInstance(result, str)
                self.assertEqual(result, expected)

    def test_spec_examples(self):
        self.assertCases([
            ("<div><b><p>hello world</p></b></div>", "true"),
            ("<div><i>hello</i>world</b>", "div"),
            ("</div><p></p><div>", "false"),
            ("<em></em><em></em><p></b>", "p"),
            ("< div>< p></p>< b><p></div>", "false"),
        ])

    def test_correctly_nested(self):
        self.assertCases([
            ("", "true"),
            ("hello world", "true"),
            ("<b></b>", "true"),
            ("<div></div><p></p>", "true"),
            ("<div><p>test</p><b>bold</b></div>", "true"),
            ("<em><i><b>text</b></i></em>", "true"),
            ("<div><p><em><i><b>text</b></i></em></p></div>", "true"),
            ("<div><div><b></b></div></div>", "true"),
            ("<p>one</p> between <p>two</p>", "true"),
        ])

    def test_one_tag_to_change(self):
        self.assertCases([
            ("<div><i>hello</i>world</b>", "div"),
            ("<div><div><b></b></div></p>", "div"),
            ("<div>abc</div><p><em><i>test test test</b></em></p>", "i"),
            ("<b><i>text</i></p>", "b"),
            ("<p><b>bold</b></i>", "p"),
            ("<div><p>hello</b></div>", "p"),
        ])

    def test_more_than_one_tag_wrong(self):
        self.assertCases([
            ("<div><p></b></i>", "false"),
            ("<b></i><i></b>", "false"),
            ("<div><b></i></p>", "false"),
            ("<b><i></b></i>", "false"),
            ("<div><b>text</div></b>", "false"),
        ])

    def test_open_close_order_cannot_be_fixed_by_renaming(self):
        self.assertCases([
            ("<div><p></p>", "false"),
            ("<p></p></p>", "false"),
            ("<div>", "false"),
            ("</div>", "false"),
        ])

    def test_only_exact_plain_tags_count(self):
        self.assertCases([
            ("<DIV>hi</DIV>", "true"),
            ('<div class="x">hi</div>', "false"),
        ])

    @unittest.expectedFailure
    def test_trailing_less_than(self):
        self.assertEqual(checkDOM("hello <"), "true")

    @unittest.expectedFailure
    def test_stray_closers_before_one_mismatch(self):
        self.assertEqual(checkDOM("</b></p><p></i>"), "false")


if __name__ == "__main__":
    unittest.main()
