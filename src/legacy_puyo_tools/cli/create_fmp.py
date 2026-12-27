# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to create a FMP file used by Puyo Puyo! 15th Anniversary and 7."""

import logging
from pathlib import Path

import cloup
import PIL
from PIL import Image

from legacy_puyo_tools.cli._argopts import (
    fmp_options,
    input_argument,
    output_argument,
    padding_option,
)
from legacy_puyo_tools.cli._logger import setup_logger
from legacy_puyo_tools.formats.fmp import Fmp
from legacy_puyo_tools.typing import FmpFontSize

logger = logging.getLogger("legacy_puyo_tools")


@cloup.command()
@cloup.version_option()
@input_argument("Path to the image file containing character graphics.")
@output_argument("Path to the resulting FMP file.")
@fmp_options()
@padding_option()
def create_fmp(
    input_file: Path,
    output_file: Path,
    font_size: FmpFontSize,
    padding: int,
) -> None:
    """Create a FMP file from an image."""
    setup_logger()

    try:
        with (
            Image.open(input_file) as im,
            output_file.open("wb") as ofp,
        ):
            Fmp.read_image(im, font_size=font_size, padding=padding).encode(ofp)
    except PIL.UnidentifiedImageError:
        logger.exception("The file given is not an image")
