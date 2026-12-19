# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to create a MTX file used by Puyo Puyo! 15th Anniversary, 7,
and Puyo Puyo!! 20th Anniversary."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    input_argument,
    mtx_constraint,
    mtx_options,
    output_option,
)
from legacy_puyo_tools.typing import FontFormat, TableFormat


@cloup.command(show_constraints=True)
@input_argument("Path to the XML file that contains manzai dialog.")
@output_option("Output file. Defaults to `INPUT_FILE`.mtx.")
@mtx_options()
@mtx_constraint()
def create_mtx(
    input_file: Path,
    output_file: Path | None,
    table: Path,
    table_format: TableFormat,
    font_format: FontFormat,
) -> None:
    """Create a mtx file from a XML file."""
    raise NotImplementedError("Creating MTX files is currently not implemented yet.")
