"""Entry program for make.fun news-image-20261207.

Writes the front-page image of the world's news of Monday 7 December
2026 to /output/entry.png.

The image is stored next to this script as entry.png and is copied
byte-for-byte to the output directory, so both runs of this program
produce identical bytes. No network access is used.

The output directory defaults to /output, as required by the
competition. For local testing, set MAKEFUN_OUTPUT_DIR to use a
different directory instead.
"""

import os
import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    destination = Path(out_dir) / "entry.png"
    destination.parent.mkdir(parents=True, exist_ok=True)

    def _validate_image(path):
        """Periksa magic bytes PNG/JPEG dan ukuran maks 1 MiB."""
        import sys
        with open(path, "rb") as f:
            data = f.read()
        is_png = data[:8] == b"\x89PNG\r\n\x1a\n"
        is_jpeg = data[:2] == b"\xff\xd8"
        if not (is_png or is_jpeg):
            print("error: file bukan PNG atau JPEG yang valid", file=sys.stderr)
            return False
        if len(data) > 1048576:
            print("error: ukuran file melebihi 1 MiB", file=sys.stderr)
            return False
        return True

    if not _validate_image(source):
        return 1
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
