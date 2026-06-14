import os
from convert import markdown_to_html_node
from extract import extract_markdown_title
from security import security_path


def read_file(file):
    source_path = os.path.abspath(file)
    if not os.path.exists(source_path) or not os.path.isfile(source_path):
        raise ValueError(f"{source_path} file doesn't exists")
    security_path(source_path)
    with open(source_path, "r") as f:
        return f.read()


def write_file(file, content):
    destination_path = os.path.abspath(file)
    security_path(destination_path, False)
    with open(destination_path, "w") as f:
        f.write(content)


def generate_page(from_path, template_path, dest_path, base_path):
    message = f"Generating page from {from_path} to {dest_path}"
    message += f" using {template_path}"
    print(message)
    markdown = read_file(from_path)
    template = read_file(template_path)
    markdown_node = markdown_to_html_node(markdown)
    html = markdown_node.to_html()
    title = extract_markdown_title(markdown)
    content = template.replace('{{ Title }}', title)
    content = content.replace('{{ Content }}', html)
    content = content.replace('href="/', f'href="{base_path}')
    content = content.replace('src="/', f'src="{base_path}')
    write_file(dest_path, content)


def generate_content(source, template, destination, base_path):
    source_path = os.path.abspath(source)
    destination_path = os.path.abspath(destination)
    if not os.path.isdir(source_path):
        basename = os.path.splitext(os.path.basename(destination))[0]
        dirname = os.path.dirname(destination)
        dest_name = f'{dirname}/{basename}.html'
        return generate_page(source_path, template, dest_name, base_path)
    if not os.path.exists(destination_path):
        security_path(destination_path, False)
        os.mkdir(destination_path)
    dir_content = os.listdir(source_path)
    for content in dir_content:
        source_content = os.path.join(source_path, content)
        destination_content = os.path.join(destination, content)
        generate_content(
            source_content, template, destination_content, base_path
        )
