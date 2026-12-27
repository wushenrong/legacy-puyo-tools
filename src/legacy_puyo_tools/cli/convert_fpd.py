# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to convert a FPD file from Puyo Puyo! 15th Anniversary and 7."""

import logging
from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import input_argument, output_argument
from legacy_puyo_tools.cli._logger import setup_logger
from legacy_puyo_tools.formats import FileFormatDecodeError
from legacy_puyo_tools.formats.fpd import Fpd

logger = logging.getLogger("legacy_puyo_tools")


@cloup.command()
@input_argument("Path to the FPD file containing character data.")
@output_argument("Path to the resulting CSV file.")
def convert_fpd(input_file: Path, output_file: Path) -> None:
    """Extract characters from a FPD file to a CSV table."""
    setup_logger()

    try:
        with (
            input_file.open("rb") as ifp,
            output_file.open("w", encoding="utf-8", newline="") as ofp,
        ):
            Fpd.decode(ifp).write_csv(ofp)
    except FileFormatDecodeError:
        logger.exception("The file given is not a FPD file")
