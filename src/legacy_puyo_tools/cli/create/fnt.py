# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI program to create a FNT file used by Puyo Puyo!! 20th Anniversary."""

from pathlib import Path
from typing import TypedDict, Unpack

import cloup
from PIL import Image

from legacy_puyo_tools.cli._argopts import (
    fnt_constraint,
    fnt_options,
    get_output_path,
    input_argument,
    output_option,
    padding_option,
)
from legacy_puyo_tools.formats._csv import CSV_TABLE_HEADER
from legacy_puyo_tools.formats.fnt import Fnt
from legacy_puyo_tools.typing import FntFormatVersion


class _FNTOpts(TypedDict):
    fnt_version: FntFormatVersion
    fnt_graphic: Path
    font_height: int
    font_width: int


@cloup.command(show_constraints=True)
@input_argument(
    f"Path to CSV file with the following header: {','.join(CSV_TABLE_HEADER)}"
)
@output_option("Output file. Defaults to `INPUT_FILE`.fnt.")
@fnt_options()
@fnt_constraint()
@padding_option()
def create_fnt(
    input_file: Path, output_file: Path | None, padding: int, **kwargs: Unpack[_FNTOpts]
) -> None:
    """Create a fnt file from a CSV table containing character and width.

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

    with get_output_path(input_file, output_file, ".fnt").open("wb") as out_fp:
        fnt.encode(out_fp, version=kwargs["fnt_version"])
