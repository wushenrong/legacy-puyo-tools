# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""Tests for creating and converting fmp formats.

The sample data is the following string sectioned off by language:
ABC, 123, bo fo mo fo, 123, A, ' ', ra ri ru re ro (hiragana and katakana), A".
"""

from pathlib import Path
from typing import NamedTuple

import pytest
from click.testing import CliRunner
from PIL import Image
from pytest_regressions.file_regression import FileRegressionFixture
from pytest_regressions.image_regression import ImageRegressionFixture

from legacy_puyo_tools.cli.convert_fmp import convert_fmp
from legacy_puyo_tools.cli.create_fmp import create_fmp
from legacy_puyo_tools.formats import FileFormatDecodeError
from legacy_puyo_tools.formats.fmp import Fmp


class _FileArgs(NamedTuple):
    input: str
    output: str


class _FmpConvertOpts(NamedTuple):
    font_size: int
    columns: int


@pytest.mark.parametrize(
    ("args", "opts"),
    [
        (_FileArgs("ark.fmp", "ark.png"), _FmpConvertOpts(14, 5)),
        (_FileArgs("fusion.fmp", "fusion.png"), _FmpConvertOpts(8, 6)),
    ],
    ids=("ark_14", "fusion_8"),
)
def test_fmp_conversion(
    image_regression: ImageRegressionFixture,
    tmp_path: Path,
    lazy_datadir: Path,
    args: _FileArgs,
    opts: _FmpConvertOpts,
) -> None:
    """Test converting a fmp file."""
    cli_runner = CliRunner()

    output_path = tmp_path / args.output

    input_arguments = [
        "--font-size",
        str(opts.font_size),
        "--columns",
        str(opts.columns),
        str(lazy_datadir / "originals" / args.input),
        str(output_path),
    ]

    result = cli_runner.invoke(convert_fmp, input_arguments)

    assert result.exit_code == 0

    with Image.open(output_path) as converted_image:
        image_regression.check(converted_image)


@pytest.mark.parametrize(
    ("files", "font_size"),
    [
        (_FileArgs("ark.png", "ark.fmp"), 14),
        (_FileArgs("fusion.png", "custom_table.fmp"), 8),
        (_FileArgs("colored_ark.png", "colored_ark.fmp"), 14),
    ],
    ids=("ark_14", "fusion_8", "colored_ark_14"),
)
def test_fmp_creation(
    file_regression: FileRegressionFixture,
    tmp_path: Path,
    lazy_datadir: Path,
    files: _FileArgs,
    font_size: int,
) -> None:
    """Test creating a fmp file."""
    cli_runner = CliRunner()

    output_path = tmp_path / files.output

    input_arguments = [
        "--font-size",
        str(font_size),
        str(lazy_datadir / "originals" / files.input),
        str(output_path),
    ]

    result = cli_runner.invoke(create_fmp, input_arguments)

    assert result.exit_code == 0

    file_regression.check(output_path.read_bytes(), extension=".fmp", binary=True)


def test_fmp_exceptions(lazy_datadir: Path) -> None:
    """Test rasing exceptions when the inputs are incorrect."""
    test_fmp = lazy_datadir / "originals" / "colored_ark.fmp"
    test_image = lazy_datadir / "originals" / "colored_ark.png"

    with (
        pytest.raises(
            ValueError,
            match=r"The size of the character graphics or padding is incorrect\.",
        ),
        Image.open(test_image) as im,
    ):
        Fmp.read_image(im, font_size=8)

    with pytest.raises(FileFormatDecodeError), test_fmp.open(mode="rb") as fp:
        Fmp.decode(fp, font_size=8)
