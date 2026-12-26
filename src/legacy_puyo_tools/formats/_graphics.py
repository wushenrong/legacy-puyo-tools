# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""Functions to convert font graphics to and from the fmp and fnt formats."""

import logging
from collections.abc import Callable, Sequence
from math import ceil
from typing import BinaryIO, NamedTuple

import numpy as np
from PIL import Image

from legacy_puyo_tools.typing import BitmapGraphic

BITS_PER_PIXEL = 4
PIXELS_PER_BYTE = 2


logger = logging.getLogger("legacy-puyo-tools.formats")


class _TableArgs(NamedTuple):
    rows: int
    columns: int


class _GraphicArgs(NamedTuple):
    graphic_height: int
    graphic_width: int
    font_height: int
    font_width: int
    padding: int


def parse_4bpp_graphic(graphic_data: bytes, graphic_width: int) -> BitmapGraphic:
    graphic: list[list[int]] = []

    for row in range(0, len(graphic_data), graphic_width):
        graphic_row: list[int] = []

        for byte in graphic_data[row : row + graphic_width]:
            # Swap byte order as the graphics data is little endian
            lower_nibble, upper_nibble = (byte >> BITS_PER_PIXEL), byte & 0xF
            graphic_row.extend((upper_nibble, lower_nibble))

        graphic.append(graphic_row)

    return np.array(graphic, dtype=np.bool)


def write_4bpp_graphics(fp: BinaryIO, graphics: BitmapGraphic) -> None:
    logger.debug("Writing character graphics to %s", fp.name)

    for row in graphics:
        for col in range(0, row.size, PIXELS_PER_BYTE):
            # Swap byte order as FMP is little endian
            lower_nubble = row[col]
            upper_nibble = row[col + 1]
            byte = np.ubyte(upper_nibble << BITS_PER_PIXEL | lower_nubble)

            fp.write(byte.tobytes())

    logger.debug("Completed writing character graphics to %s", fp.name)


def _parse_graphics[T: BitmapGraphic](
    im: Image.Image,
    table_info: _TableArgs,
    graphic_info: _GraphicArgs,
    cast: Callable[[BitmapGraphic], T],
) -> list[T]:
    graphics: list[T] = []

    for row in range(table_info.rows):
        for col in range(table_info.columns):
            graphic_xpos = col * graphic_info.graphic_width + graphic_info.padding
            graphic_ypos = row * graphic_info.graphic_height + graphic_info.padding

            graphics.append(
                cast(
                    np.asarray(
                        im.crop((
                            graphic_xpos,
                            graphic_ypos,
                            graphic_xpos + graphic_info.font_width,
                            graphic_ypos + graphic_info.font_height,
                        )),
                        dtype=np.bool,
                    )
                )
            )

    return graphics


def parse_graphics_from_image[T: BitmapGraphic](
    im: Image.Image,
    font_height: int,
    font_width: int,
    padding: int,
    *,
    cast: Callable[[BitmapGraphic], T],
) -> list[T]:
    logger.debug(
        "Reading character graphics from image",
        extra={
            "font_height": font_height,
            "font_width": font_width,
            "padding": padding,
        },
    )

    if im.mode != "1":
        im = im.convert("1", dither=Image.Dither.NONE)

    graphic_height = font_height + (padding * 2)
    graphic_width = font_width + (padding * 2)

    hd, hr = divmod(im.height, graphic_height)
    wd, wr = divmod(im.width, graphic_width)

    if hr != 0 or wr != 0:
        raise ValueError("The size of the character graphics or padding is incorrect.")

    return _parse_graphics(
        im,
        _TableArgs(hd, wd),
        _GraphicArgs(graphic_height, graphic_width, font_height, font_width, padding),
        cast,
    )


def write_graphics_to_image(
    font: Sequence[BitmapGraphic],
    font_height: int,
    font_width: int,
    width: int,
    padding: int,
) -> Image.Image:
    logger.debug(
        "Writing character graphics to image",
        extra={
            "font_height": font_height,
            "font_width": font_width,
            "columns": width,
            "padding": padding,
        },
    )

    height = ceil(len(font) / width)

    graphic_height = font_height + (padding * 2)
    graphic_width = font_width + (padding * 2)

    image = Image.new("1", (graphic_width * width, graphic_height * height))

    for row in range(height):
        for col in range(width):
            image.paste(
                Image.fromarray(np.pad(font[(row * width) + col], padding)),
                (col * graphic_width, row * graphic_height),
            )

    logger.debug("Completed writing character graphics to image")

    return image
