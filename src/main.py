import logging
import sys
from pathlib import Path

from copy_static import copy_static_to_site_output
from generate_page import generate_pages_recursive


def main():
    logging.basicConfig(level=logging.INFO, format="%(message)s")

    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    project_root = Path(__file__).resolve().parent.parent
    docs_dir = project_root / "docs"

    copy_static_to_site_output(docs_dir, project_root)

    generate_pages_recursive(
        project_root / "content",
        project_root / "template.html",
        docs_dir,
        basepath,
    )


if __name__ == "__main__":
    main()
