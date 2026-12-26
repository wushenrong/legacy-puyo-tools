# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI to decompress files used by the Nintendo DS and 3DS."""

from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    input_argument,
    output_argument,
)
from legacy_puyo_tools.compression import lz11


@cloup.group()
@cloup.version_option()
def app() -> None:
    """A tool to decompress files used by the Nintendo DS and 3DS."""


@app.command(name="lz11")
@input_argument("Path to a LZ11 compressed file.")
@output_argument("Output file. Defaults to ")
@cloup.option("comp", help="Decompress a LZ11 file with a COMP header.", is_flag=True)
def decompress_lz11(input_file: Path, output_file: Path, comp: bool) -> None:
    """Decompress a LZ11 compressed file."""
    with (
        input_file.open("rb") as ifp,
        output_file.open("wb+") as ofp,
    ):
        if comp:
            lz11.decompress_comp(ifp, ofp)
        else:
            lz11.decompress_lz11(ifp, ofp)
