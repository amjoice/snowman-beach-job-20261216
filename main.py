"""Copy the pre-rendered entry picture to /output/entry.png.

Stdlib only: the grading sandbox is plain python:3.13-slim with no Pillow,
so the artwork ships as entry.png (rendered by render.py) and this program
just places it where the grader reads it, world-readable.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    os.umask(0o022)
    source = Path(__file__).resolve().parent / "entry.png"
    output_dir = Path("/output")
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        output_dir = Path("output")
        output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    os.chmod(destination, 0o644)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
