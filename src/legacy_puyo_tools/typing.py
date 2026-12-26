# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""Custom primitive types and aliases used by modules in legacy-puyo-tools."""

from typing import Literal, NewType

import numpy as np

type BitmapGraphic = np.ndarray[tuple[int, int], np.dtype[np.bool]]
"""A 4 bits per pixel, black and white, little-endian bitmap that stores the
graphical data of a character. Pixels are stored row by row, in top-to-bottom and
left-to-right order.

This is a numpy type, use numpy functions and operation to not have a performance
degradation.

You should use the more specific
:py:class:`legacy_puyo_tools.typing.FmpCharacterGraphic` or
:py:class:`legacy_puyo_tools.typing.FntCharacterGraphic` depending on which font
graphics format you are using.
"""

type FontFormat = Literal["FNT", "FPD"]
"""The available font formats that the MTX converter and creator can use to convert text."""

type TableFormat = Literal[FontFormat, "CSV"]

# Fmp

FmpCharacterGraphic = NewType("FmpCharacterGraphic", BitmapGraphic)
"""A BitmapGraphic for the FMP format."""

type FmpFontSize = Literal[8, 14]
"""The available font sizes that the fmp format supports in pixels."""

# Fnt

FntCharacterGraphic = NewType("FntCharacterGraphic", BitmapGraphic)
"""A BitmapGraphic for the FNT format."""

type FntFormatVersion = Literal["PTE", "NDS", "GCIX", "GVRT", "PSP"]
"""The available format versions that the fnt supports.

The PTE version is how Puyo Text Editor encodes fnt.
"""

# Mtx

type MtxString = list[int]
"""A list of indexes that points to a character in the fpd character table."""
