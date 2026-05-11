from pathlib import Path
from typing import Union

from extract_title import extract_title
from markdown_to_html_node import markdown_to_html_node

PathLike = Union[Path, str]


def generate_page(from_path: Path, template_path: Path, dest_path: Path) -> None:
    print(
        "Generating page from "
        f"{from_path} to {dest_path} using {template_path}"
    )

    markdown = from_path.read_text(encoding="utf-8")
    template = template_path.read_text(encoding="utf-8")

    content_html = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)

    page = template.replace("{{ Title }}", title).replace(
        "{{ Content }}",
        content_html,
    )

    dest_path.parent.mkdir(parents=True, exist_ok=True)
    dest_path.write_text(page, encoding="utf-8")


def generate_pages_recursive(
    dir_path_content: PathLike,
    template_path: PathLike,
    dest_dir_path: PathLike,
) -> None:
    content_root = Path(dir_path_content)
    tpl = Path(template_path)
    dest_root = Path(dest_dir_path)

    for md_path in sorted(content_root.rglob("*.md")):
        relative_md = md_path.relative_to(content_root)
        dest_path = dest_root / relative_md.with_suffix(".html")
        generate_page(md_path, tpl, dest_path)
