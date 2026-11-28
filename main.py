"""news-image-20261127 entry: one image, one day of world news.

Friday 27 November 2026, 38 stories in a single 1024x1024 newspaper
front page. The picture itself is stored next to this file as base64
text (entry.png.b64); this program only decodes it into the output
directory. Same bytes every run: no randomness, no clock, no network.
Python 3.13, standard library only.
"""

import base64
import os
from hashlib import sha256
from pathlib import Path

ONE_MIB = 1024 * 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"

# SHA-256 of the decoded entry.png — the program refuses to write
# anything else, so a corrupted payload can never reach the output.
EXPECTED_SHA256 = "4fd31dc7cb0db8a5894201af887e3f73bfe28fcdf6340e685363df7872b3d32e"

ROOT = Path(__file__).resolve().parent
PAYLOAD = ROOT / "entry.png.b64"


def read_payload() -> bytes:
    text = PAYLOAD.read_text(encoding="ascii")
    image = base64.b64decode(text)
    if image[:8] != PNG_MAGIC:
        raise ValueError("payload is not a PNG image")
    if len(image) > ONE_MIB:
        raise ValueError(f"entry is {len(image)} bytes, over the 1 MiB cap")
    if sha256(image).hexdigest() != EXPECTED_SHA256:
        raise ValueError("decoded entry does not match its expected SHA-256")
    return image


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.png").write_bytes(read_payload())


if __name__ == "__main__":
    main()
