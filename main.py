"""Snowman on His First Beach Job: The Melting Ice Cream Seller.

Writes the entry picture to /output/entry.png. The picture is an original
1024x1024 illustration committed beside this program as entry.png: a snowman
in a paper seller's hat and bow tie, proudly holding up a triple-scoop cone
beside his striped beach cart while meltwater drips off him into a puddle,
his carrot nose droops, and a seagull supervises his first shift. He is not
melting. He is simply becoming more refreshing by the minute, and the puddle
at his feet is, officially, a splash pool for very small customers.
"""

import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
OUTPUT = Path("/output/entry.png")
MAX_BYTES = 1_048_576
EXPECTED_SIZE = (1024, 1024)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width and height from a PNG's IHDR chunk."""
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk where one belongs")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    size = png_dimensions(data)
    if size != EXPECTED_SIZE:
        raise ValueError(f"entry.png is {size[0]}x{size[1]}, expected 1024x1024")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)

    written = OUTPUT.read_bytes()
    if written != data:
        raise ValueError("the picture at /output/entry.png differs from entry.png")
    print(f"wrote {len(written)} bytes (1024x1024 PNG) to {OUTPUT}")


if __name__ == "__main__":
    main()
