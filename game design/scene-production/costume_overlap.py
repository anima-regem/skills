"""Compare two aligned, binary costume masks. Requires Pillow."""

import argparse
from pathlib import Path

from PIL import Image, ImageChops


def read_mask(path):
    with Image.open(path) as source:
        if source.mode not in ("1", "L", "I;16", "I"):
            raise ValueError(f"{path} must be a monochrome or grayscale mask")
        # Check full precision before converting, since L clips every value above 255.
        white = 65535 if source.mode in ("I;16", "I") else 255
        colors = source.convert("I").getcolors(2)
        if not colors or {value for _, value in colors} != {0, white}:
            raise ValueError(f"{path} needs a white costume on black with no gray pixels")
        mask = source.convert("L")
    x0, y0, x1, y1 = mask.getbbox()
    if x0 == 0 or y0 == 0 or x1 == mask.width or y1 == mask.height:
        raise ValueError(f"{path} touches the frame. Check for clipping or inverted colors")
    return mask


def overlap(first, second):
    if first.size != second.size:
        raise ValueError("Export both masks with the same camera and resolution")
    shared = ImageChops.darker(first, second).histogram()[255]
    union = ImageChops.lighter(first, second).histogram()[255]
    return shared, union


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("first", type=Path)
    parser.add_argument("second", type=Path)
    args = parser.parse_args()
    try:
        shared, union = overlap(read_mask(args.first), read_mask(args.second))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"{shared} / {union} = {shared / union:.2%}")
