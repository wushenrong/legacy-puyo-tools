# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""Tests for creating and converting fpd formats.

The sample data is the following string sectioned off by language:
ABC, 123, bo fo mo fo, 123, A, ' ', ra ri ru re ro (hiragana and katakana), A".
"""

from pathlib import Path

import pytest
from click.testing import CliRunner
from pytest_regressions.file_regression import FileRegressionFixture

from legacy_puyo_tools.cli.convert_fpd import convert_fpd
from legacy_puyo_tools.cli.create_fpd import create_fpd
from legacy_puyo_tools.formats import FileFormatDecodeError, FileFormatEncodeError
from legacy_puyo_tools.formats.fpd import Fpd


def test_fpd_conversion(
    file_regression: FileRegressionFixture, tmp_path: Path, lazy_datadir: Path
) -> None:
    """Test converting a fpd file."""
    cli_runner = CliRunner()

    output_path = tmp_path / "custom.csv"

    input_arguments = [str(lazy_datadir / "originals" / "sample.fpd"), str(output_path)]

    result = cli_runner.invoke(convert_fpd, input_arguments)

    assert result.exit_code == 0

    file_regression.check(
        output_path.read_text(encoding="utf-8"), encoding="utf-8", extension=".csv"
    )


def test_fpd_creation(
    file_regression: FileRegressionFixture, tmp_path: Path, lazy_datadir: Path
) -> None:
    """Test creating a fpd file."""
    cli_runner = CliRunner()

    output_path = tmp_path / "custom.fpd"

    input_arguments = [str(lazy_datadir / "originals" / "sample.csv"), str(output_path)]

    result = cli_runner.invoke(create_fpd, input_arguments)

    assert result.exit_code == 0

    file_regression.check(output_path.read_bytes(), extension=".fpd", binary=True)


def test_fpd_to_string(lazy_datadir: Path) -> None:
    """Test converting to a string from a fpd character table."""
    fpd_file = lazy_datadir / "originals" / "sample.fpd"
    sample_string = "ABC123波泼摸佛一二三A らりるれろラリルレロA"

    with fpd_file.open("rb") as fp:
        assert str(Fpd.decode(fp)) == sample_string


def test_fpd_lookup(lazy_datadir: Path) -> None:
    """Test looking up a character and index from a fpd character table."""
    fpd_file = lazy_datadir / "originals" / "sample.fpd"

    with fpd_file.open("rb") as fp:
        fpd_data = Fpd.decode(fp)

    # The 6th index in the sample fpd data should be '3'
    assert fpd_data[5] == "3"

    # The character '佛' in the sample fpd data should be the 9th index
    assert fpd_data.get_index("佛") == 9  # ruff: ignore[magic-value-comparison]

    # The 13th index in the sample fpd data should be the "second" 'A'
    assert fpd_data[13] == "A"


def test_fpd_exceptions(lazy_datadir: Path) -> None:
    """Test rasing exceptions when the input files are in the invalid format."""
    invalid_fpd = lazy_datadir / "originals" / "invalid.fpd"
    invalid_csv = lazy_datadir / "originals" / "invalid.csv"
    surrogate_csv = lazy_datadir / "originals" / "surrogate.csv"
    surrogate_fpd = lazy_datadir / "originals" / "surrogate.fpd"

    with invalid_fpd.open("rb") as fpd_fp, pytest.raises(FileFormatDecodeError):
        Fpd.decode(fpd_fp)

    with (
        invalid_csv.open("r", encoding="utf-8", newline="") as invalid_csv_fp,
        pytest.raises(FileFormatDecodeError),
    ):
        Fpd.read_csv(invalid_csv_fp)

    with (
        surrogate_csv.open("r", encoding="utf-8", newline="") as surrogate_csv_fp,
        surrogate_fpd.open("wb") as surrogate_fpd_fp,
        pytest.raises(FileFormatEncodeError) as exc_info,
    ):
        Fpd.read_csv(surrogate_csv_fp).encode(surrogate_fpd_fp)

    assert isinstance(exc_info.value.__cause__, UnicodeEncodeError)
