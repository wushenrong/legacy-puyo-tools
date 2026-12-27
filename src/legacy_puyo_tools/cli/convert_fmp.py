# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to convert a FMP file from Puyo Puyo! 15th Anniversary and 7."""

import logging
from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    fmp_options,
    input_argument,
    output_argument,
    padding_option,
    table_options,
)
from legacy_puyo_tools.cli._logger import setup_logger
from legacy_puyo_tools.formats._base import FileFormatDecodeError
from legacy_puyo_tools.formats.fmp import Fmp
from legacy_puyo_tools.typing import FmpFontSize

logger = logging.getLogger("legacy_puyo_tools")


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
    setup_logger()

    try:
        with input_file.open("rb") as ifp:
            Fmp.decode(ifp, font_size=font_size).write_image(columns, padding).save(
                output_file
            )
    except FileFormatDecodeError:
        logger.exception("The file given is not a FMP file")
