#!/usr/bin/env python3
"""Build the ZIP used by Claude's custom-skill uploader.

Claude expects a skill directory at the ZIP root (for example,
``excalidraw-design/SKILL.md``), not a repository checkout.  This helper
packages the canonical skill tree and its scripts/profiles without requiring
Git, npm, or third-party Python packages.

Examples::

    python3 package/build_claude_skill_zip.py --check
    python3 package/build_claude_skill_zip.py
    python3 package/build_claude_skill_zip.py --output /tmp/excalidraw.zip
"""

from __future__ import annotations

import argparse
import os
from pathlib import Path, PurePosixPath
import stat
import sys
import zipfile


ROOT = Path(__file__).resolve().parents[1]
SKILL_NAME = "excalidraw-design"
SKILL_DIR = ROOT / "skills" / SKILL_NAME
LICENSE_FILE = ROOT / "LICENSE"
DEFAULT_OUTPUT = ROOT / "dist" / f"{SKILL_NAME}-claude-skill.zip"
MAX_UNCOMPRESSED_BYTES = 30 * 1024 * 1024
FIXED_TIMESTAMP = (1980, 1, 1, 0, 0, 0)


def iter_skill_files() -> list[Path]:
    """Return packaged files in stable order, rejecting unsafe links."""

    if not SKILL_DIR.is_dir():
        raise ValueError(f"missing skill directory: {SKILL_DIR}")
    files: list[Path] = []
    for path in sorted(SKILL_DIR.rglob("*")):
        relative = path.relative_to(SKILL_DIR)
        if any(part == "__pycache__" for part in relative.parts) or path.suffix == ".pyc":
            continue
        if path.is_symlink():
            raise ValueError(f"symlinks are not allowed in a custom skill ZIP: {path}")
        if path.is_file():
            files.append(path)
        elif not path.is_dir():
            raise ValueError(f"unsupported filesystem entry: {path}")
    return files


def validate(files: list[Path]) -> int:
    """Validate the upload layout and return its uncompressed payload size."""

    skill_md = SKILL_DIR / "SKILL.md"
    if skill_md not in files:
        raise ValueError(f"{SKILL_DIR}/SKILL.md is required")
    if not skill_md.read_text(encoding="utf-8").strip():
        raise ValueError(f"{skill_md} is empty")
    bundled_license = SKILL_DIR / "LICENSE"
    if bundled_license not in files or bundled_license.read_bytes() != LICENSE_FILE.read_bytes():
        raise ValueError("The skill must ship a copy of the repository LICENSE.")
    payload_size = sum(path.stat().st_size for path in files)
    if payload_size > MAX_UNCOMPRESSED_BYTES:
        raise ValueError(
            f"skill payload is {payload_size} bytes; limit is {MAX_UNCOMPRESSED_BYTES} bytes"
        )
    for path in files:
        archive_name = PurePosixPath(SKILL_NAME, path.relative_to(SKILL_DIR).as_posix())
        if archive_name.is_absolute() or ".." in archive_name.parts:
            raise ValueError(f"unsafe archive path: {archive_name}")
    return payload_size


def zip_info(name: str, *, directory: bool = False) -> zipfile.ZipInfo:
    """Return a reproducible ZIP entry with normal Unix permissions."""

    info = zipfile.ZipInfo(name if directory else name)
    info.date_time = FIXED_TIMESTAMP
    info.create_system = 3  # Unix
    info.external_attr = (
        (stat.S_IFDIR | 0o755) << 16 | 0x10
        if directory
        else (stat.S_IFREG | 0o644) << 16
    )
    info.compress_type = zipfile.ZIP_DEFLATED
    return info


def build(output: Path, files: list[Path]) -> None:
    """Write a deterministic ZIP at *output*."""

    output.parent.mkdir(parents=True, exist_ok=True)
    temporary = output.with_name(f".{output.name}.tmp")
    try:
        with zipfile.ZipFile(temporary, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
            directories = {SKILL_NAME}
            for path in files:
                relative = path.relative_to(SKILL_DIR).as_posix()
                parent = PurePosixPath(relative).parent
                while str(parent) not in ("", "."):
                    directories.add(f"{SKILL_NAME}/{parent.as_posix()}")
                    parent = parent.parent
            for directory in sorted(directories):
                archive.writestr(zip_info(f"{directory}/", directory=True), b"")
            for path in files:
                relative = path.relative_to(SKILL_DIR).as_posix()
                name = f"{SKILL_NAME}/{relative}"
                archive.writestr(zip_info(name), path.read_bytes())
        os.replace(temporary, output)
    finally:
        if temporary.exists():
            temporary.unlink()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help=f"ZIP path (default: {DEFAULT_OUTPUT.relative_to(ROOT)})",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the skill tree without writing an archive",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        files = iter_skill_files()
        payload_size = validate(files)
        if args.check:
            print(f"OK: {len(files)} files, {payload_size} uncompressed bytes")
            return 0
        build(args.output, files)
        print(f"Wrote {args.output} ({len(files)} files, {payload_size} uncompressed bytes)")
        return 0
    except (OSError, ValueError, UnicodeError) as error:
        print(f"build_claude_skill_zip: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
