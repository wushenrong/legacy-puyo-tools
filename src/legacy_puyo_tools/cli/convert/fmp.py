# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to convert a FMP file from Puyo Puyo! 15th Anniversary and 7."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    fmp_options,
    get_output_path,
    input_argument,
    output_option,
    padding_option,
    table_options,
)
from legacy_puyo_tools.formats.fmp import Fmp
from legacy_puyo_tools.typing import FmpFontSize


@cloup.command()
@input_argument("Path to the fmp file containing graphics data.")
@output_option("Output file. Defaults to `INPUT_FILE`.png")
@fmp_options()
@padding_option()
@table_options()
def convert_fmp(
    input_file: Path,
    output_file: Path | None,
    font_size: FmpFontSize,
    columns: int,
    padding: int,
) -> None:
    """Extract character graphics from a fmp file to an image.

    Image format defaults to PNG.
    """
    with input_file.open("rb") as ifp:
        Fmp.decode(ifp, font_size=font_size).write_image(
            columns,
            padding,
        ).save(get_output_path(input_file, output_file, ".png"))
