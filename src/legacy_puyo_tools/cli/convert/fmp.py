# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to convert a FMP file from Puyo Puyo! 15th Anniversary and 7."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    fmp_options,
    input_argument,
    output_argument,
    padding_option,
    table_options,
)
from legacy_puyo_tools.formats.fmp import Fmp
from legacy_puyo_tools.typing import FmpFontSize


@cloup.command()
@input_argument("Path to the FMP file containing graphics data.")
@output_argument("Path to the resulting FMP file.")
@fmp_options()
@table_options(require_columns=True)
@padding_option()
def convert_fmp(
    input_file: Path,
    output_file: Path,
    font_size: FmpFontSize,
    columns: int,
    padding: int,
) -> None:
    """Extract character graphics from a FMP file to an image.

    Image format defaults to PNG.
    """
    with input_file.open("rb") as ifp:
        Fmp.decode(ifp, font_size=font_size).write_image(
            columns,
            padding,
        ).save(output_file)
