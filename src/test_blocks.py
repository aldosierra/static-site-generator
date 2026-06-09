import unittest
from blocks import BlockType, markdown_to_blocks, block_to_block_type


class TestMarkdownToBlocks(unittest.TestCase):
    def test_split_three_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        results = [
            "This is **bolded** paragraph",
            "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
            "- This is a list\n- with items"
        ]
        blocks = markdown_to_blocks(md)

        self.assertEqual(len(blocks), 3)
        self.assertListEqual(blocks, results)

    def test_split_three_with_blank_lines_blocks(self):
        md = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line






- This is a list
- with items
"""
        results = [
            "This is **bolded** paragraph",
            "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
            "- This is a list\n- with items"
        ]
        blocks = markdown_to_blocks(md)

        self.assertEqual(len(blocks), 3)
        self.assertListEqual(blocks, results)

    def test_split_four_with_code_block(self):
        md = """
This is **bolded** paragraph




This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line



```js
const names = samples.map(x => x.name);
for (const name of names) {
    console.log(name ?? 'world!');
}
```


- This is a list
- with items
"""
        results = [
            "This is **bolded** paragraph",
            "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
            "```js\nconst names = samples.map(x => x.name);\nfor (const name of names) {\n    console.log(name ?? 'world!');\n}\n```",
            "- This is a list\n- with items"
        ]
        blocks = markdown_to_blocks(md)

        self.assertEqual(len(blocks), len(results))
        self.assertListEqual(blocks, results)

    def test_empty_block(self):
        md = ""
        results = []
        blocks = markdown_to_blocks(md)

        self.assertEqual(len(blocks), len(results))
        self.assertListEqual(blocks, results)

    def test_one_block(self):
        md = """




This is just one block!




"""
        results = [
            "This is just one block!"
        ]
        blocks = markdown_to_blocks(md)

        self.assertEqual(len(blocks), len(results))
        self.assertListEqual(blocks, results)

    def test_two_and_end_block(self):
        md = """




This is just one block!



This is the ending block!
"""
        results = [
            "This is just one block!",
            "This is the ending block!"
        ]
        blocks = markdown_to_blocks(md)

        self.assertEqual(len(blocks), len(results))
        self.assertListEqual(blocks, results)


class TestBlockToBlockType(unittest.TestCase):
    def test_code_block(self):
        md = """
```
const test = {obj: { nest: { sample: "test" } } };
console.log(test.obj.nest.sample);

for (const sample in test) {
    console.log(`sample: ${sample}\nValue: ${test[sample]}`)
}
```
"""
        block = markdown_to_blocks(md)
        print(md)
        block_type = block_to_block_type(block[0])
        self.assertEqual(block_type, BlockType.CODE)


if __name__ == "__main__":
    unittest.main()
