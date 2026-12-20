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
def decompress_lz11(input_file: Path, output_file: Path) -> None:
    """Decompress a LZ11 compressed file."""
    with (
        input_file.open("rb") as ifp,
        output_file.open("wb+") as ofp,
    ):
        if ifp.peek(4) == lz11.COMP_LZ11_MAGIC_NUMBER:
            ifp.read(4)

        lz11.decompress_lz11(ifp, ofp)
