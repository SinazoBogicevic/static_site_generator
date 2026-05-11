import logging
import shutil
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


def clean_destination(dest_dir: Path) -> None:
    if dest_dir.exists():
        shutil.rmtree(dest_dir)
    dest_dir.mkdir(parents=True)


def copy_directory_recursive(src_dir: Path, dest_dir: Path) -> None:
    for entry in sorted(src_dir.iterdir(), key=lambda p: p.name.lower()):
        dest_path = dest_dir / entry.name
        if entry.is_file():
            shutil.copy2(entry, dest_path)
            logger.info("Copied %s -> %s", entry.resolve(), dest_path.resolve())
        elif entry.is_dir():
            dest_path.mkdir(parents=True, exist_ok=True)
            copy_directory_recursive(entry, dest_path)


def copy_static_to_site_output(
    site_output_dir: Path,
    project_root: Optional[Path] = None,
) -> None:
    root = project_root or Path(__file__).resolve().parent.parent
    static_dir = root / "static"
    if not static_dir.is_dir():
        raise FileNotFoundError(f"Source directory not found: {static_dir}")
    clean_destination(site_output_dir)
    copy_directory_recursive(static_dir, site_output_dir)
