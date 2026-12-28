"""Trophy Loaf: write the entry image to /output/entry.png.

The image is a 1024x1024 JPEG (the gate accepts a whole PNG or JPEG
at that size, at most 1 MiB); it is copied out byte for byte.
"""

import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


MAX_BYTES = 1_048_576  # the gate's 1 MiB cap


def check(source: str) -> None:
    """Fail loudly rather than ship an image the gate would refuse."""
    size = os.path.getsize(source)
    if size > MAX_BYTES:
        raise SystemExit(f"entry image is {size} bytes, over the 1 MiB gate")
    with open(source, "rb") as handle:
        magic = handle.read(3)
    if magic != b"\xff\xd8\xff":  # JPEG start-of-image marker
        raise SystemExit("entry image is not a JPEG")


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    check(source)
    destination = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    os.makedirs(os.path.dirname(destination) or ".", exist_ok=True)
    shutil.copyfile(source, destination)


if __name__ == "__main__":
    main()
