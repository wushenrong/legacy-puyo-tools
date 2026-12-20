# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to create a FPD file used by Puyo Puyo! 15th Anniversary and 7."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import input_argument, output_argument
from legacy_puyo_tools.formats._csv import CSV_TABLE_HEADER
from legacy_puyo_tools.formats.fpd import Fpd


@cloup.command()
@input_argument(
    f"Path to CSV file with the following header: {','.join(CSV_TABLE_HEADER)}"
)
@output_argument("Path to the resulting FPD.")
def create_fpd(input_file: Path, output_file: Path) -> None:
    """Create a FPD file from a CSV table containing character and width."""
    with (
        input_file.open("r", encoding="utf-8", newline="") as ifp,
        output_file.open("wb") as ofp,
    ):
        Fpd.read_csv(ifp).encode(ofp)
