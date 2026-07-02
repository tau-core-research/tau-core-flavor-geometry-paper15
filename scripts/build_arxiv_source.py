#!/usr/bin/env python3
"""Build a compact arXiv source archive for Paper 15."""

from __future__ import annotations

import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "paper15_submission_source"
ZIP = ROOT / "arxiv_submission_source.zip"
EXCLUDED_SUFFIXES = {".aux", ".log", ".out", ".toc", ".pdf", ".synctex.gz"}


def include(path: Path) -> bool:
    if not path.is_file():
        return False
    if path.name == "main.pdf":
        return False
    return not any(str(path).endswith(suffix) for suffix in EXCLUDED_SUFFIXES)


def main() -> None:
    if ZIP.exists():
        ZIP.unlink()
    with zipfile.ZipFile(ZIP, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(SRC.rglob("*")):
            if include(path):
                zf.write(path, path.relative_to(SRC))
    print(f"wrote {ZIP}")


if __name__ == "__main__":
    main()
