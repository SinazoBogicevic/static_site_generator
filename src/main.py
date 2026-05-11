import logging
from pathlib import Path

from copy_static import copy_static_to_public
from generate_page import generate_pages_recursive


def main():
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    project_root = Path(__file__).resolve().parent.parent
    copy_static_to_public(project_root)

    generate_pages_recursive(
        project_root / "content",
        project_root / "template.html",
        project_root / "public",
    )


if __name__ == "__main__":
    main()
