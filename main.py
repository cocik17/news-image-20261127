"""Entry for make.fun news-image-20261127 (Python 3.13, standard library only).

The entry is one image, stored beside this file as base64 text in
entry.png.b64, summing up the world's news of Friday 27 November 2026.
The program decodes it to the output directory as entry.png, after
checking it is a PNG within the competition's 1 MiB limit. It writes
the same bytes on every run (the image is fixed data, no randomness,
no network, no clock).
"""

import base64
import os

_MAX_BYTES = 1024 * 1024  # competition cap: entry image at most 1 MiB

_HERE = os.path.dirname(os.path.abspath(__file__))
_SRC = os.path.join(_HERE, "entry.png.b64")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(_SRC, "rb") as f:
        data = base64.b64decode(f.read())
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("entry.png.b64 does not decode to a PNG image")
    if len(data) > _MAX_BYTES:
        raise ValueError("decoded entry.png exceeds the 1 MiB limit")
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
