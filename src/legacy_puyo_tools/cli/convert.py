# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI to convert files used by older Puyo games to an editable file format."""

import logging
from pathlib import Path

import cloup
from cloup.constraints import If, require_one

from legacy_puyo_tools.cli._argopts import (
    extract_option,
    fmp_options,
    input_argument,
    mtx_constraint,
    mtx_options,
    output_argument,
    padding_option,
    table_options,
)
from legacy_puyo_tools.cli._logger import setup_logger
from legacy_puyo_tools.formats._base import FileFormatDecodeError
from legacy_puyo_tools.formats.fmp import Fmp
from legacy_puyo_tools.formats.fnt import Fnt
from legacy_puyo_tools.formats.fpd import Fpd
from legacy_puyo_tools.formats.mtx import Mtx
from legacy_puyo_tools.typing import FmpFontSize, FontFormat, TableFormat

logger = logging.getLogger("legacy_puyo_tools")


@cloup.group()
@cloup.version_option()
def app() -> None:
    """A tool to convert files used by older Puyo games to an editable file."""


@app.command("fmp")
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


@app.command("fnt")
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
    setup_logger()

    with input_file.open("rb") as ifp:
        fnt = Fnt.decode(ifp)

    with output_file.open("w", encoding="utf-8", newline="") as ofp:
        fnt.write_csv(ofp)

    if not extract_graphics:
        return

    if fnt.has_graphics():
        fnt.write_image(columns, padding).save(output_file)
    else:
        logger.warning(
            "No character graphics was found in the FNT file. Skipped extracting graphics."
        )


@app.command("fpd")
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


@app.command("mtx", show_constraints=True)
@input_argument("Path to the MTX file.")
@output_argument("Path to the resulting XML file.")
@mtx_options()
@mtx_constraint()
def convert_mtx(
    input_file: Path,
    output_file: Path,
    table: Path,
    table_format: TableFormat,
    font_format: FontFormat,
) -> None:
    """Extract text from a MTX file."""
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
        output_file.open("wb") as ofp,
    ):
        ofp.write(Mtx.decode(ifp).write_xml(font))


if __name__ == "__main__":
    app()
