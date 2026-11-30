"""Write the two original PNG inputs for the single M1 smoke cell."""

import struct
import zlib
from pathlib import Path

SIZE = 256
# WorldEd build 20261119d, config/Rules.txt, bitmap 0 (ground).
GRASS = bytes((117, 117, 47))
DIRT = bytes((120, 70, 20))
# WorldEd's empty vegetation color.
EMPTY_VEGETATION = bytes((0, 0, 0))


def png_chunk(kind: bytes, data: bytes) -> bytes:
    payload = kind + data
    return struct.pack(">I", len(data)) + payload + struct.pack(">I", zlib.crc32(payload))


def write_png(path: Path, pixels: bytes) -> None:
    stride = SIZE * 3
    scanlines = b"".join(b"\0" + pixels[y:y + stride] for y in range(0, len(pixels), stride))
    header = struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0)
    path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + png_chunk(b"IHDR", header)
        + png_chunk(b"IDAT", zlib.compress(scanlines, level=9))
        + png_chunk(b"IEND", b"")
    )


if __name__ == "__main__":
    destination = Path(__file__).resolve().parent
    field = GRASS * SIZE
    # Three squares wide, directly beside the east side of the planned shed.
    route = GRASS * 130 + DIRT * 3 + GRASS * (SIZE - 133)
    ground = field * 80 + route * 80 + field * (SIZE - 160)
    write_png(destination / "m1-smoke.png", ground)
    write_png(destination / "m1-smoke_veg.png", EMPTY_VEGETATION * SIZE * SIZE)
