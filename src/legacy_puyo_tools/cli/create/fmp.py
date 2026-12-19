# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to create a FMP file used by Puyo Puyo! 15th Anniversary and 7."""

from pathlib import Path

import cloup
from PIL import Image

from legacy_puyo_tools.cli._argopts import (
    fmp_options,
    get_output_path,
    input_argument,
    output_option,
    padding_option,
)
from legacy_puyo_tools.formats.fmp import Fmp
from legacy_puyo_tools.typing import FmpFontSize


@cloup.command()
@cloup.version_option()
@input_argument("Path to the image file containing character graphics.")
@output_option("Output file. Defaults to `INPUT_FILE`.fmp.")
@fmp_options()
@padding_option()
def create_fmp(
    input_file: Path,
    output_file: Path | None,
    font_size: FmpFontSize,
    padding: int,
) -> None:
    """Create a fmp file from an image."""
    with (
        Image.open(input_file) as im,
        get_output_path(input_file, output_file, ".fmp").open("wb") as ofp,
    ):
        Fmp.read_image(im, font_size=font_size, padding=padding).encode(ofp)
