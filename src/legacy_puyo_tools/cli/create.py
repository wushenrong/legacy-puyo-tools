# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI to create files used by older Puyo Puyo games."""

import logging
from pathlib import Path
from typing import TypedDict, Unpack

import cloup
import PIL
from PIL import Image

from legacy_puyo_tools.cli._argopts import (
    fmp_options,
    fnt_constraint,
    fnt_options,
    input_argument,
    mtx_constraint,
    mtx_options,
    output_argument,
    padding_option,
)
from legacy_puyo_tools.cli._logger import setup_logger
from legacy_puyo_tools.formats._base import FileFormatEncodeError
from legacy_puyo_tools.formats._csv import CSV_TABLE_HEADER
from legacy_puyo_tools.formats.fmp import Fmp
from legacy_puyo_tools.formats.fnt import Fnt
from legacy_puyo_tools.formats.fpd import Fpd
from legacy_puyo_tools.typing import (
    FmpFontSize,
    FntFormatVersion,
    FontFormat,
    TableFormat,
)

logger = logging.getLogger("legacy_puyo_tools")


@cloup.group()
@cloup.version_option()
def app() -> None:
    """A tool to create files used by older Puyo Puyo games."""


@app.command("fmp")
@input_argument("Path to the image file containing character graphics.")
@output_argument("Path to the resulting FMP file.")
@fmp_options()
@padding_option()
def create_fmp(
    input_file: Path,
    output_file: Path,
    font_size: FmpFontSize,
    padding: int,
) -> None:
    """Create a FMP file from an image."""
    setup_logger()

    try:
        with (
            Image.open(input_file) as im,
            output_file.open("wb") as ofp,
        ):
            Fmp.read_image(im, font_size=font_size, padding=padding).encode(ofp)
    except PIL.UnidentifiedImageError:
        logger.exception("The file given is not an image")


class _FNTOpts(TypedDict):
    fnt_version: FntFormatVersion
    fnt_graphic: Path
    font_height: int
    font_width: int


@app.command("fnt", show_constraints=True)
@input_argument(
    f"Path to CSV file with the following header: {','.join(CSV_TABLE_HEADER)}"
)
@output_argument("Path to the resulting FNT file.")
@fnt_options()
@fnt_constraint()
@padding_option()
def create_fnt(
    input_file: Path, output_file: Path, padding: int, **kwargs: Unpack[_FNTOpts]
) -> None:
    """Create a FNT file from a CSV table containing character and width.

    Able to create multiple versions used by the Nintendo DS, Wii, or the
    PlayStation Portable.
    """
    with input_file.open("r", encoding="utf-8", newline="") as ifp:
        fnt = Fnt.read_csv(
            ifp, font_height=kwargs["font_height"], font_width=kwargs["font_width"]
        )

    if kwargs["fnt_graphic"]:
        with Image.open(kwargs["fnt_graphic"]) as im:
            fnt.add_graphics(
                im,
                font_height=kwargs["font_height"],
                font_width=kwargs["font_width"],
                padding=padding,
            )

    with output_file.open("wb") as ofp:
        fnt.encode(ofp, version=kwargs["fnt_version"])


@app.command("fpd")
@input_argument(
    f"Path to CSV file with the following header: {','.join(CSV_TABLE_HEADER)}"
)
@output_argument("Path to the resulting FPD.")
def create_fpd(input_file: Path, output_file: Path) -> None:
    """Create a FPD file from a CSV table containing character and width."""
    setup_logger()

    try:
        with (
            input_file.open("r", encoding="utf-8", newline="") as ifp,
            output_file.open("wb") as ofp,
        ):
            Fpd.read_csv(ifp).encode(ofp)
    except FileFormatEncodeError:
        logger.exception("Unable to encode the CSV file as a FPD file")


@app.command("mtx", show_constraints=True)
@input_argument("Path to the XML file that contains manzai dialog.")
@output_argument("Path to the resulting MTX file.")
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


if __name__ == "__main__":
    app()
