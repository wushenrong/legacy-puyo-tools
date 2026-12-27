# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""File formats that the older Puyo Puyo games uses."""

from legacy_puyo_tools.formats._base import (
    CharacterTable,
    FileFormat,
    FileFormatDecodeError,
    FileFormatEncodeError,
    FileFormatError,
)

__all__ = [
    "CharacterTable",
    "FileFormat",
    "FileFormatDecodeError",
    "FileFormatEncodeError",
    "FileFormatError",
]
