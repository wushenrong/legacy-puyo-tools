# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""Fmp conversion tool for older Puyo games.

This module supports the encoding and decoding of the FMP file format in tandem with the
FPD file format to show characters in Puyo Puyo! 15th Anniversary and Puyo Puyo 7.
"""

from __future__ import annotations

import io
import os
from typing import BinaryIO

import attrs
from PIL import Image

from legacy_puyo_tools.exceptions import FileFormatError
from legacy_puyo_tools.formats._graphics import (
    PIXELS_PER_BYTE,
    parse_4bpp_graphic,
    parse_graphics_from_image,
    write_4bpp_graphic,
    write_graphics_to_image,
)
from legacy_puyo_tools.formats.base import FileFormat
from legacy_puyo_tools.typing import FmpCharacterGraphic, FmpFontSize


@attrs.define
class Fmp(FileFormat):
    """The FMP file format.

    FMP is a file format that stores the graphical data of characters that are
    listed in the :py:class:`legacy_puyo_tools.formats.Fpd` format.
    """

    font: list[FmpCharacterGraphic]
    """List of character graphics whose indices matches the character it represents in
    the FPD."""

    font_size: FmpFontSize
    """The width and height of the graphics in pixels, either 8 or 14 pixels."""

    @classmethod
    def decode(cls, fp: BinaryIO, *, font_size: FmpFontSize = 14) -> Fmp:
        """Decode a FMP file from a file-like object.

        Arguments:
            fp:
                A file-like object in binary mode pointing to a FPD file.
            font_size:
                The size of the character graphics in pixels.

        Returns:
            A FMP character graphics table.

        Raises:
            io.UnsupportedOperation:
                The file handler does not support seek operations.
            FileFormatError:
                The size of the FMP is not correct for the given font size.
        """
        if not fp.seekable():
            raise io.UnsupportedOperation(
                "Unable to perform seek operations on the file handler."
            )

        graphic_width = font_size // PIXELS_PER_BYTE

        # Accounting for the upper and lower half of the font
        graphic_size = graphic_width**2 * 2

        if fp.seek(0, os.SEEK_END) % graphic_size != 0:
            raise FileFormatError(
                "The size of the FMP is incorrect for the given font size."
            )

        fp.seek(0)

        graphics: list[FmpCharacterGraphic] = []

        while graphic := fp.read(graphic_size):
            graphics.append(
                FmpCharacterGraphic(parse_4bpp_graphic(graphic, graphic_width))
            )

        return cls(graphics, font_size)

    def encode(self, fp: BinaryIO) -> None:
        """Encode the FMP format to a file-like object.

        Arguments:
            fp: The file-like object in binary mode pointing to a file that will
            contain the FMP data.
        """
        for graphic in self.font:
            write_4bpp_graphic(fp, graphic.reshape(-1))

    @classmethod
    def read_image(
        cls,
        im: Image.Image,
        *,
        font_size: FmpFontSize = 14,
        padding: int = 1,
    ) -> Fmp:
        """Create a FMP format from a Pillow image.

        Arguments:
            im:
                A Pillow image, non-black and white images will be converted
                using Pillow's default dithering options.
            font_size:
                The size of the character graphics in pixels.
            padding:
                The amount of padding around the characters in pixels.

        Returns:
            An FMP format that contains character graphics from the image object.
        """
        return cls(
            parse_graphics_from_image(
                im, font_size, font_size, padding, FmpCharacterGraphic
            ),
            font_size,
        )

    def write_image(
        self,
        columns: int,
        padding: int,
    ) -> Image.Image:
        """Create a Pillow image from the FMP format.

        Arguments:
            padding:
                The amount of padding around the characters in pixels.
            columns:
                The number of columns per row.

        Returns:
            An image object that contains character graphics in the FMP format.
        """
        return write_graphics_to_image(
            self.font, self.font_size, self.font_size, columns, padding
        )
