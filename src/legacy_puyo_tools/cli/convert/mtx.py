# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to convert a MTX file from Puyo Puyo! 15th Anniversary, 7,
and Puyo Puyo!! 20th Anniversary."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    get_output_path,
    input_argument,
    mtx_constraint,
    mtx_options,
    output_option,
)
from legacy_puyo_tools.formats.fnt import Fnt
from legacy_puyo_tools.formats.fpd import Fpd
from legacy_puyo_tools.formats.mtx import Mtx
from legacy_puyo_tools.typing import FontFormat, TableFormat


@cloup.command(show_constraints=True)
@input_argument("Path to the mtx file.")
@output_option("Output file. Defaults to `INPUT_FILE`.xml")
@mtx_options()
@mtx_constraint()
def convert_mtx(
    input_file: Path,
    output_file: Path | None,
    table: Path,
    table_format: TableFormat,
    font_format: FontFormat,
) -> None:
    """Extract text from a mtx file."""
    if table_format == "CSV":
        with table.open("r", encoding="utf-8", newline="") as table_fp:
            if font_format == "FNT":
                font = Fnt.read_csv(table_fp)
            elif font_format == "FPD":
                font = Fpd.read_csv(table_fp)
    else:
        with table.open("rb") as table_fp:
            if table_format == "FNT":
                font = Fnt.decode(table_fp)
            elif table_format == "FPD":
                font = Fpd.decode(table_fp)

    with (
        input_file.open("rb") as ifp,
        get_output_path(input_file, output_file, ".xml").open("wb") as ofp,
    ):
        ofp.write(Mtx.decode(ifp).write_xml(font))
