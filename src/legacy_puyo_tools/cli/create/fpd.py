# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to create a FPD file used by Puyo Puyo! 15th Anniversary and 7."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    get_output_path,
    input_argument,
    output_option,
)
from legacy_puyo_tools.formats._csv import CSV_TABLE_HEADER
from legacy_puyo_tools.formats.fpd import Fpd


@cloup.command()
@input_argument(
    f"Path to CSV file with the following header: {','.join(CSV_TABLE_HEADER)}"
)
@output_option("Output file. Defaults to `INPUT_FILE`.fpd.")
def create_fpd(input_file: Path, output_file: Path | None) -> None:
    """Create a fpd file from a CSV table containing character and width."""
    with (
        input_file.open("r", encoding="utf-8", newline="") as ifp,
        get_output_path(input_file, output_file, ".fpd").open("wb") as ofp,
    ):
        Fpd.read_csv(ifp).encode(ofp)
