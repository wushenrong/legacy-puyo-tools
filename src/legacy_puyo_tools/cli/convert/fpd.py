# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to convert a FPD file from Puyo Puyo! 15th Anniversary and 7."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    get_output_path,
    input_argument,
    output_option,
)
from legacy_puyo_tools.formats.fpd import Fpd


@cloup.command()
@input_argument("Path to the fpd file containing character data.")
@output_option("Output file. Defaults to `INPUT_FILE`.csv")
def convert_fpd(input_file: Path, output_file: Path | None) -> None:
    """Extract characters from a fpd file to a CSV table."""
    with (
        input_file.open("rb") as ifp,
        get_output_path(input_file, output_file, ".csv").open(
            "w", encoding="utf-8", newline=""
        ) as ofp,
    ):
        Fpd.decode(ifp).write_csv(ofp)
