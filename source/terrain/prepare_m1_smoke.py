"""Write the original terrain masks and zombie heatmap for the M1 smoke cell."""

import struct
import zlib
from pathlib import Path

SIZE = 256
CHUNK_SIZE = 8
HEATMAP_SIZE = SIZE // CHUNK_SIZE
# WorldEd build 20261119d, config/Rules.txt, bitmap 0 (ground).
GRASS = bytes((117, 117, 47))
DIRT = bytes((120, 70, 20))
# WorldEd's empty vegetation color.
EMPTY_VEGETATION = bytes((0, 0, 0))


def png_chunk(kind: bytes, data: bytes) -> bytes:
    payload = kind + data
    return struct.pack(">I", len(data)) + payload + struct.pack(">I", zlib.crc32(payload))


def write_png(path: Path, size: int, pixels: bytes) -> None:
    stride = size * 3
    scanlines = b"".join(b"\0" + pixels[y:y + stride] for y in range(0, len(pixels), stride))
    header = struct.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)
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
    write_png(destination / "m1-smoke.png", SIZE, ground)
    write_png(destination / "m1-smoke_veg.png", SIZE, EMPTY_VEGETATION * SIZE * SIZE)

    # Native256: one red-intensity sample per 8×8 chunk. Leave the player spawn cold.
    unpopulated = bytes(3)
    populated = bytes((16, 0, 0))
    heatmap = b"".join(
        populated if 17 <= x < 21 and 13 <= y < 17 else unpopulated
        for y in range(HEATMAP_SIZE)
        for x in range(HEATMAP_SIZE)
    )
    write_png(destination / "m1-smoke-zombies.png", HEATMAP_SIZE, heatmap)
