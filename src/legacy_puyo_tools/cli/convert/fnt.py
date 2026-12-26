# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to convert a FNT file from Puyo Puyo!! 20th Anniversary."""

from pathlib import Path

import cloup
from cloup.constraints import If, require_one

from legacy_puyo_tools.cli._argopts import (
    extract_option,
    input_argument,
    output_argument,
    padding_option,
    table_options,
)
from legacy_puyo_tools.formats.fnt import Fnt


@cloup.command()
@input_argument("Path to the FNT file containing character and graphics data.")
@output_argument("Path the the resulting CSV file.")
@extract_option()
@table_options()
@padding_option()
@cloup.constraint(If("extract_graphics", require_one), ["columns"])
def convert_fnt(
    input_file: Path,
    output_file: Path,
    extract_graphics: bool,
    columns: int,
    padding: int,
) -> None:
    """Extract characters from a FNT file to a CSV table.

    Optionally character graphics can also be extract to an image if available.
    Image format defaults to PNG.
    """
    with input_file.open("rb") as ifp:
        fnt = Fnt.decode(ifp)

    with output_file.open("w", encoding="utf-8", newline="") as ofp:
        fnt.write_csv(ofp)

    if not extract_graphics:
        return

    if fnt.has_graphics():
        fnt.write_image(columns, padding).save(output_file)
    else:
        cloup.echo("No graphics found. Not extracting graphics.", err=True)
