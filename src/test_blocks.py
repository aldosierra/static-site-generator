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
        block_type = block_to_block_type(block[0])
        self.assertEqual(block_type, BlockType.CODE)

    def test_headers_block(self):
        md = """
# Header 1

## Header 2

### Header 3

#### Header 4

##### Header 5

###### Header 6

####### Paragraph
"""
        blocks = markdown_to_blocks(md)
        block_types = [block_to_block_type(block) for block in blocks]
        expected = [
            BlockType.HEADING,
            BlockType.HEADING,
            BlockType.HEADING,
            BlockType.HEADING,
            BlockType.HEADING,
            BlockType.HEADING,
            BlockType.PARAGRAPH
        ]
        self.assertListEqual(block_types, expected)

    def test_order_list(self):
        md = """
1. First
2. Second
3. Third
4. Fourth
"""
        block = markdown_to_blocks(md)
        block_type = block_to_block_type(block[0])
        self.assertEqual(block_type, BlockType.ORDERED_LIST)

    def test_unorder_list(self):
        md = """
- First
- Second
- Third
- Fourth
"""
        block = markdown_to_blocks(md)
        block_type = block_to_block_type(block[0])
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)

    def test_quote_block(self):
        md = """
> This is a quote block
> Im still quoting
> The second last line of the quote block
>The end of the quote block
"""
        block = markdown_to_blocks(md)
        block_type = block_to_block_type(block[0])
        self.assertEqual(block_type, BlockType.QUOTE)

    def test_invalid_quote_blocks(self):
        md = """
> This is a quote line
This is not
> Another quote line

This is a normal paragraph
> This is a quote
Another normal paragraph

> This is a quote
> Im still quoting
I broke the quote

This is not a quote block
> Im still quoting
>Another quote
"""
        blocks = markdown_to_blocks(md)
        block_types = [block_to_block_type(block) for block in blocks]
        expected = [
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH
        ]
        self.assertListEqual(block_types, expected)

    def test_invalid_order_list(self):
        md = """
1. First
Second
3. Third

First
2. Second
3. Third


1. First
2. Second
Third

1.First
2. Second
3. Third

1. 
2. Second
3. Third
"""
        blocks = markdown_to_blocks(md)
        block_types = [block_to_block_type(block) for block in blocks]
        expected = [
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH
        ]
        self.assertListEqual(block_types, expected)

    def test_invalid_unorder_list(self):
        md = """
- First
Second
- Third

First
- Second
- Third

- First
- Second
Third

-First
- Second
- Third

- 
- Second
- Third
"""
        blocks = markdown_to_blocks(md)
        block_types = [block_to_block_type(block) for block in blocks]
        expected = [
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH,
            BlockType.PARAGRAPH
        ]
        self.assertListEqual(block_types, expected)

    def test_all_block_types(self):
        md = """
# Blocks to test

1. Ordered list
2. Unordered list
3. Code block
4. Header block
5. Quote block
6. Paragraph

```js
async function(data) {
    const testKey = `${data.obj1}-${data.obj2}-${data.obj3}`
    if (testKey?.length < 1) {
        throw "Error"
    }
    const {data: testData} = await GetTestData(testKey);
    if (testData?.data?.length < 1) {
        throw "Error"
    }
    return testData.data;
}
```

## Second header

The same blocks to test but in unordered list

- Ordered list
- Unordered list
- Code block
- Header block
- Quote block
- Paragraph

### Third header

The same blocks to test but in quotes

> Ordered list
> Unordered list
> Code block
> Header block
> Quote block
> Paragraph
"""
        blocks = markdown_to_blocks(md)
        block_types = [block_to_block_type(block) for block in blocks]
        expected = [
            BlockType.HEADING,
            BlockType.ORDERED_LIST,
            BlockType.CODE,
            BlockType.HEADING,
            BlockType.PARAGRAPH,
            BlockType.UNORDERED_LIST,
            BlockType.HEADING,
            BlockType.PARAGRAPH,
            BlockType.QUOTE
        ]
        self.assertListEqual(block_types, expected)


if __name__ == "__main__":
    unittest.main()
