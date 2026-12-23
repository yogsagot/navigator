"""The website's favicon, drawn once as a 16 x 16 grid of DOS Navigator's VGA colours and written three ways
into ``tools/website/static/``: ``favicon.svg`` (what a browser of today shows at any size), ``favicon.ico``
(16, 32 and 48 pixels, for the others and for whatever asks for ``/favicon.ico``) and ``apple-touch-icon.png``
(a phone's home screen).  The build copies them; they are committed, so it needs nothing to make them.

Not the application's icon (``packaging/share/icons/``): its double frames and lines of text run together
at 16 pixels.  This is the same picture with one pixel for each thing, in the default scheme's colours --
the light grey menu bar with red hotkeys, two dark grey panels (the active one framed in white with its title
and the cursor bar on cyan, the passive one in light grey), yellow column titles, the key bar below.

The PNG and ICO bytes are written here with ``zlib`` and ``struct``, not Pillow, so the files are the same
on every machine and ``--check`` can compare them byte for byte.

    ./venv/bin/python tools/website/favicon.py          # write them
    ./venv/bin/python tools/website/favicon.py --check  # exit 1 when one is stale
"""

from __future__ import annotations

import argparse
import struct
import sys
import zlib
from pathlib import Path

STATIC = Path(__file__).resolve().parent / "static"

#: The default scheme's VGA colours (``navigator/styles/themes/default.nss``).
COLOURS = {
    "K": (0x00, 0x00, 0x00),  # black: the bars' words, the cursor bar's name
    "R": (0xAA, 0x00, 0x00),  # red: the bars' hotkeys and key numbers
    "G": (0xAA, 0xAA, 0xAA),  # light grey: the menu bar, the key bar, the passive panel's frame
    "D": (0x55, 0x55, 0x55),  # dark grey: the panels
    "P": (0xD8, 0xD8, 0xD8),  # pale grey: file names
    "W": (0xFF, 0xFF, 0xFF),  # white: the active panel's frame, a directory
    "C": (0x00, 0xAA, 0xAA),  # cyan: the active panel's title, the cursor bar
    "Y": (0xFF, 0xFF, 0x55),  # yellow: column titles
}

#: The picture, a row a line: the menu bar (0), the active panel on the left and the passive one on the
#: right (1-13), the key bar (14-15).
GRID = (
    "GRKKGRKKKGRKKGGG",
    "WWCCCCWWGGGGGGGG",
    "WDDYYDDWGDDYYDDG",
    "WDPPPDDWGDPPPPDG",
    "WDDDDDDWGDDDDDDG",
    "WCKKKCCWGDPPDDDG",
    "WDDDDDDWGDDDDDDG",
    "WDPPPPDWGDPPPDDG",
    "WDDDDDDWGDDDDDDG",
    "WDPPDDDWGDWWWDDG",
    "WDDDDDDWGDDDDDDG",
    "WDPPPDDWGDPPDDDG",
    "WDDDDDDWGDDDDDDG",
    "WWWWWWWWGGGGGGGG",
    "GRKKGRKKGRKKGRKK",
    "GGGGGGGGGGGGGGGG",
)

SIZE = 16
#: The ICO's sizes, each a whole multiple of the grid so every pixel stays square.
ICO_SCALES = (1, 2, 3)
#: The touch icon: 180 pixels, the grid at 11 a pixel (176) on a black border.
TOUCH_SIZE, TOUCH_SCALE = 180, 11


def svg() -> str:
    """The grid as SVG: a rectangle a run of one colour in a row, drawn with crisp edges."""
    rects = []
    for y, row in enumerate(GRID):
        x = 0
        while x < SIZE:
            end = x
            while end < SIZE and row[end] == row[x]:
                end += 1
            red, green, blue = COLOURS[row[x]]
            rects.append(f'  <rect x="{x}" y="{y}" width="{end - x}" height="1" fill="#{red:02X}{green:02X}{blue:02X}"/>')
            x = end
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" shape-rendering="crispEdges">\n'
            '  <!-- Written by tools/website/favicon.py from its grid; change it there. -->\n'
            + "\n".join(rects) + "\n</svg>\n")


def pixels(scale: int, size: int | None = None) -> list[list[tuple[int, int, int]]]:
    """The grid *scale* times over, centred in *size* pixels (the grid's own size by default) on black."""
    size = size or SIZE * scale
    border = (size - SIZE * scale) // 2
    image = [[COLOURS["K"]] * size for _ in range(size)]
    for y in range(SIZE * scale):
        for x in range(SIZE * scale):
            image[border + y][border + x] = COLOURS[GRID[y // scale][x // scale]]
    return image


def png(image: list[list[tuple[int, int, int]]]) -> bytes:
    """*image* as an 8-bit RGB PNG."""
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    height, width = len(image), len(image[0])
    raw = b"".join(b"\x00" + bytes(channel for pixel in row for channel in pixel) for row in image)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9))
            + chunk(b"IEND", b""))


def ico() -> bytes:
    """An ICO of PNG images (what every browser since IE 11 reads), one a size of :data:`ICO_SCALES`."""
    images = [png(pixels(scale)) for scale in ICO_SCALES]
    header = struct.pack("<HHH", 0, 1, len(images))
    offset = len(header) + 16 * len(images)
    entries = b""
    for scale, data in zip(ICO_SCALES, images):
        side = SIZE * scale
        entries += struct.pack("<BBBBHHII", side, side, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
    return header + entries + b"".join(images)


def files() -> dict[str, bytes]:
    """Each file's name under ``static/`` and what it holds."""
    return {
        "favicon.svg": svg().encode("utf-8"),
        "favicon.ico": ico(),
        "apple-touch-icon.png": png(pixels(TOUCH_SCALE, TOUCH_SIZE)),
    }


def main(argv: list[str]) -> int:
    """Write :func:`files` into ``static/``, or with ``--check`` say which of them differ and return 1."""
    parser = argparse.ArgumentParser(description="Write the website's favicon files into tools/website/static/.")
    parser.add_argument("--check", action="store_true", help="exit 1 when a file is missing or stale; write nothing")
    args = parser.parse_args(argv)
    stale = []
    for name, data in files().items():
        path = STATIC / name
        if args.check:
            if not path.is_file() or path.read_bytes() != data:
                stale.append(name)
        else:
            path.write_bytes(data)
            print(f"wrote {path}")
    for name in stale:
        print(f"{STATIC / name} is stale: run tools/website/favicon.py", file=sys.stderr)
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
