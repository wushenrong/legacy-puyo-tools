# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to convert a FNT file from Puyo Puyo!! 20th Anniversary."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    extract_option,
    get_output_path,
    input_argument,
    output_option,
    padding_option,
    table_options,
)
from legacy_puyo_tools.formats.fnt import Fnt


@cloup.command()
@input_argument("Path to the fnt file containing character and graphics data.")
@output_option("Output file. Defaults to `INPUT_FILE`.csv")
@extract_option()
@padding_option()
@table_options()
def convert_fnt(
    input_file: Path,
    output_file: Path | None,
    extract_graphics: bool,
    columns: int,
    padding: int,
) -> None:
    """Extract characters from a fnt file to a CSV table.

    Optionally character graphics can also be extract to an image if available.
    Image format defaults to PNG.
    """
    with input_file.open("rb") as ifp:
        fnt = Fnt.decode(ifp)

    with get_output_path(input_file, output_file, ".csv").open(
        "w", encoding="utf-8", newline=""
    ) as ofp:
        fnt.write_csv(ofp)

    if not extract_graphics:
        return

    if fnt.has_graphics():
        fnt.write_image(columns, padding).save(
            get_output_path(input_file, output_file, ".png")
        )
    else:
        cloup.echo("No graphics found. Not extracting graphics.", err=True)
