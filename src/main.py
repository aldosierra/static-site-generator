import sys
from copyfiles import copy_content
from generate import generate_content


def main():
    argv = sys.argv[1:]
    base_path = argv[0] if len(argv) > 0 else "/"
    destination = 'docs'
    copy_content('static', destination)
    generate_content('content', 'template.html', destination, base_path)


if __name__ == "__main__":
    main()
