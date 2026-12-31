# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""The CLI to decompress files used by the Nintendo DS and 3DS."""

import io
import logging
from pathlib import Path

import cloup

from legacy_puyo_tools.cli._argopts import (
    input_argument,
    output_argument,
)
from legacy_puyo_tools.cli._logger import setup_logger
from legacy_puyo_tools.compression import DecompressionError, lz11

logger = logging.getLogger("legacy_puyo_tools")


@cloup.group()
@cloup.version_option()
def app() -> None:
    """A tool to decompress files used by the Nintendo DS and 3DS."""


@app.command("lz11")
@input_argument("Path to a LZ11 compressed file.")
@output_argument("Output file. Defaults to ")
@cloup.option("comp", help="Decompress a LZ11 file with a COMP header.", is_flag=True)
def decompress_lz11(input_file: Path, output_file: Path, comp: bool) -> None:
    """Decompress a LZ11 compressed file."""
    setup_logger()

    with (
        input_file.open("rb") as ifp,
        output_file.open("wb+") as ofp,
    ):
        try:
            if comp:
                lz11.decompress_comp(ifp, ofp)
            else:
                lz11.decompress_lz11(ifp, ofp)
        except DecompressionError:
            logger.exception("Unable to decompress LZ11 compressed file")
        except io.UnsupportedOperation:
            logger.exception(
                "Unable to perform file operations on LZ11 compressed file"
            )


if __name__ == "__main__":
    app()
