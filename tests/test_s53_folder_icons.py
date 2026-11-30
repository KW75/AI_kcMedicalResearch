"""Session 53 (cont. 19): white background and larger pictures in the icons.

The Help, input, reports and output icons have a solid white square
background (square corners, like the app icon), so they show on any Desktop.
The input, reports and output pictures were enlarged 1.35x (from 73% to 98%
of the square). The app icon is unchanged.
"""
import io
import struct
from pathlib import Path

import pytest
from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
WHITE_BG = ["readme", "input", "reports", "output"]
LARGER = ["input", "reports", "output"]
MIN_FILL = 0.90


def _ico_256(name):
    data = (ROOT / "assets" / f"icon_{name}.ico").read_bytes()
    _r, _k, count = struct.unpack_from("<HHH", data, 0)
    sizes, big = [], None
    for k in range(count):
        w, h, _c, _x, _p, _bpp, size, off = struct.unpack_from("<BBBBHHII", data, 6 + 16 * k)
        sizes.append((w or 256, h or 256))
        if (w or 256) == 256:
            big = data[off:off + size]
    assert sizes == [(s, s) for s in (16, 24, 32, 48, 64, 128, 256)], name
    assert big is not None and big[:8] == b"\x89PNG\r\n\x1a\n", name
    return Image.open(io.BytesIO(big))


def _png(name):
    img = Image.open(ROOT / "assets" / f"icon_{name}.png")
    assert img.size == (1024, 1024), name
    return img


def _solid_white_square(img, name):
    img = img.convert("RGBA")
    assert img.getchannel("A").getextrema() == (255, 255), f"{name}: not fully solid"
    w, h = img.size
    for xy in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        r, g, b, _a = img.getpixel(xy)
        assert min(r, g, b) >= 250, f"{name}: corner {xy} is not white"


def _fill(img):
    """Share of the square covered by the coloured picture, on white."""
    img = img.convert("RGBA")
    canvas = Image.new("RGBA", img.size, (255, 255, 255, 255))
    canvas.alpha_composite(img)
    rgb = canvas.convert("RGB")
    diff = ImageChops.difference(rgb, Image.new("RGB", img.size, (255, 255, 255)))
    r, g, b = diff.split()
    most = ImageChops.lighter(ImageChops.lighter(r, g), b)
    box = most.point(lambda v: 255 if v > 30 else 0).getbbox()
    assert box, "empty picture"
    return max(box[2] - box[0], box[3] - box[1]) / img.size[0]


@pytest.mark.parametrize("name", WHITE_BG)
def test_png_has_a_solid_white_background(name):
    _solid_white_square(_png(name), name)


@pytest.mark.parametrize("name", WHITE_BG)
def test_ico_has_a_solid_white_background(name):
    _solid_white_square(_ico_256(name), name)


@pytest.mark.parametrize("name", LARGER)
def test_folder_png_picture_fills_its_square(name):
    assert _fill(_png(name)) >= MIN_FILL, name


@pytest.mark.parametrize("name", LARGER)
def test_folder_ico_picture_fills_its_square(name):
    assert _fill(_ico_256(name)) >= MIN_FILL, name
