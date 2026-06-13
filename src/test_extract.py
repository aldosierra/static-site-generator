from extract import extract_markdown_images, extract_markdown_links
from extract import extract_markdown_title
import unittest


class TestExtractMarkdownLinks(unittest.TestCase):
    def test_one_image(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        results = [
            ("image", "https://i.imgur.com/zjjcJKZ.png")
        ]
        self.assertListEqual(results, matches)

    def test_one_link(self):
        matches = extract_markdown_links(
            "This is text with an [link](https://boot.dev)"
        )
        results = [
            ("link", "https://boot.dev")
        ]
        self.assertListEqual(results, matches)

    def test_two_images(self):
        matches = extract_markdown_images(
            '''
            This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)
            This is another text ![second](https://i.imgur.com/adfASDF.png)
            '''
        )
        results = [
            ("image", "https://i.imgur.com/zjjcJKZ.png"),
            ("second", "https://i.imgur.com/adfASDF.png")
        ]
        self.assertListEqual(results, matches)

    def test_two_links(self):
        matches = extract_markdown_links(
            '''
            This is text with an [link](https://boot.dev)
            This is another text [second](https://www.youtube.com)
            '''
        )
        results = [
            ("link", "https://boot.dev"),
            ("second", "https://www.youtube.com")
        ]
        self.assertListEqual(results, matches)

    def test_empty_image(self):
        matches = extract_markdown_images(
            "This is text with an ![image]()"
        )
        results = [
            ("image", "")
        ]
        self.assertListEqual(results, matches)

    def test_empty_link(self):
        matches = extract_markdown_links(
            "This is text with an [link]()"
        )
        results = [
            ("link", "")
        ]
        self.assertListEqual(results, matches)

    def test_empty_alt_image(self):
        matches = extract_markdown_images(
            "This is text with an ![](https://i.imgur.com/zjjcJKZ.png)"
        )
        results = [
            ("", "https://i.imgur.com/zjjcJKZ.png")
        ]
        self.assertListEqual(results, matches)

    def test_empty_tag_link(self):
        matches = extract_markdown_links(
            "This is text with an [](https://www.youtube.com)"
        )
        results = [
            ("", "https://www.youtube.com")
        ]
        self.assertListEqual(results, matches)

    def test_empty_image_and_alt(self):
        matches = extract_markdown_images(
            "This is text with an ![]()"
        )
        results = [
            ("", "")
        ]
        self.assertListEqual(results, matches)

    def test_empty_link_and_tag(self):
        matches = extract_markdown_links(
            "This is text with an []()"
        )
        results = [
            ("", "")
        ]
        self.assertListEqual(results, matches)

    def test_wrong_fuction_image(self):
        matches = extract_markdown_links(
            "This is text with an ![image](https://i.imgur.com/adfASDF.png)"
        )
        results = []
        self.assertListEqual(results, matches)

    def test_wrong_fuction_link(self):
        matches = extract_markdown_images(
            "This is text with an [link](https://boot.dev)"
        )
        results = []
        self.assertListEqual(results, matches)

    def test_image_with_link(self):
        matches = extract_markdown_images(
            '''
            This is text with an [link](https://boot.dev)
            This is text with an ![image](https://i.imgur.com/adfASDF.png)
            This is text with an [yutu](https://www.youtube.com)
            '''
        )
        results = [
            ("image", "https://i.imgur.com/adfASDF.png")
        ]
        self.assertListEqual(results, matches)

    def test_link_with_image(self):
        matches = extract_markdown_links(
            '''
            This is text with an ![image](https://i.imgur.com/adfASDF.png)
            This is text with an [link](https://boot.dev)
            This is text with an ![gif](https://i.imgur.com/njnkSFsfa.gif)
            '''
        )
        results = [
            ("link", "https://boot.dev")
        ]
        self.assertListEqual(results, matches)


class TestExtractMarkdownTitles(unittest.TestCase):
    def test_title(self):
        md = """
# This is a title
"""
        title = extract_markdown_title(md)
        self.assertEqual(title, "This is a title")

    def test_tow_titles(self):
        md = """
# This is a title

# This should not be printed
"""
        title = extract_markdown_title(md)
        self.assertEqual(title, "This is a title")

    def test_title_without_newline(self):
        md = "# This is a title"
        title = extract_markdown_title(md)
        self.assertEqual(title, "This is a title")

    def test_empty_title(self):
        md = "## This is a title"
        title = extract_markdown_title(md)
        self.assertEqual(title, None)

    def test_title_without_trailing_space(self):
        md = "# This is a title        "
        title = extract_markdown_title(md)
        self.assertEqual(title, "This is a title")

    def test_title_without_leading_space(self):
        md = "#              This is a title"
        title = extract_markdown_title(md)
        self.assertEqual(title, "This is a title")

    def test_title_without_leading_and_trailing_space(self):
        md = "#          This is a title        "
        title = extract_markdown_title(md)
        self.assertEqual(title, "This is a title")


if __name__ == "__main__":
    unittest.main()
