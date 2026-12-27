# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""Module for supporting the FPD file format used in older Puyo games.

This module supports the encoding and decoding of the FPD file format used by Puyo Puyo!
15th Anniversary and Puyo Puyo 7.
"""

from __future__ import annotations

import csv
import logging
import struct
from io import StringIO
from typing import BinaryIO, TextIO

import attrs
from bidict import OrderedBidict

from legacy_puyo_tools.formats import (
    CharacterTable,
    FileFormat,
    FileFormatDecodeError,
    FileFormatEncodeError,
)
from legacy_puyo_tools.formats._csv import CSV_TABLE_HEADER, get_csv_reader

FPD_CHARACTER_ENTRY_FORMAT = "<HB"
"""The format of a FPD character entry. Two bytes for the character's Unicode code point
and one byte for character width."""

logger = logging.getLogger("legacy_puyo_tools.formats")


@attrs.frozen
class FpdCharacter:
    """FNT character entry."""

    code_point: str
    """A string that stores a single character that is in the Basic Multilingual Plane."""

    width: int = attrs.field(default=0x0, eq=False)
    """Width of the character, only used in the Nintendo DS versions of the games."""

    def __str__(self) -> str:
        """Return the underlying character as a string."""
        return self.code_point

    def encode(self) -> bytes:
        """Encode the character to a FPD character entry.

        Returns:
            The character's Unicode code point in little-endian and its width.

        Raises:
            UnicodeEncodeError:
                The character is not in the Basic Multilingual Plane (``U+0000`` to
                ``U+D7FF``).
        """
        try:
            return struct.pack(
                FPD_CHARACTER_ENTRY_FORMAT, ord(self.code_point), self.width
            )
        except struct.error as e:
            raise UnicodeEncodeError(
                "UTF-16",
                self.code_point,
                0,
                1,
                "Character is not in the BMP (U+0000 to U+67FF)",
            ) from e


@attrs.define
class Fpd(FileFormat, CharacterTable):
    """The FPD file format.

    FPD is a file format that stores the available characters that can be used by a Puyo
    game, mainly used by the Nintendo DS versions of Puyo Puyo! 15th Anniversary and
    Puyo Puyo 7.
    """

    entries: OrderedBidict[int, int | FpdCharacter]
    """A ordered bidirectional dictionary of FPD character entries."""

    def __getitem__(self, index: int) -> str:
        """Return a character from the FPD character table."""
        character = self.entries[index]

        while isinstance(character, int):
            character = self.entries[character]

        return str(character)

    def __str__(self) -> str:
        """Return all of the characters in the FPD character table as a string."""
        with StringIO() as string_buffer:
            for character in self.entries.inverse:
                while isinstance(character, int):
                    character = self.entries[character]  # ruff: ignore[redefined-for-or-with-target]

                string_buffer.write(str(character))

            return string_buffer.getvalue()

    def get_index(self, character: str) -> int:
        """Return the index of a character from the FPD character table."""
        return self.entries.inverse[FpdCharacter(character)]

    @classmethod
    def decode(cls, fp: BinaryIO) -> Fpd:
        """Decode a FPD file from a file-like object.

        Arguments:
            fp:
                A file-like object in binary mode that is pointing to a FPD file.

        Returns:
            A FPD character table.

        Raises:
            FileFormatDecodeError:
                The given FPD file contains entries that does not conform to the FPD
                file format.
        """
        logger.info("Decoding FPD file: %s", fp.name)

        character_table: OrderedBidict[int, int | FpdCharacter] = OrderedBidict()

        try:
            fpd_characters = struct.iter_unpack(FPD_CHARACTER_ENTRY_FORMAT, fp.read())
        except struct.error as e:
            raise FileFormatDecodeError(
                "The given FPD file contains entries that does not conform to the FPD "
                "file format."
            ) from e

        for i, (code_point, width) in enumerate(fpd_characters):
            code_point = FpdCharacter(chr(code_point), width)  # ruff: ignore[redefined-for-or-with-target]

            if (character_index := character_table.inverse.get(code_point, -1)) != -1:
                while character_table.inverse.get(character_index, -1) != -1:
                    character_index = character_table.inverse.get(character_index, -1)

                character_table.put(i, character_index)
            else:
                character_table.put(i, code_point)

        logger.info("Completed decoding FPD file: %s", fp.name)

        return cls(character_table)

    def encode(self, fp: BinaryIO) -> None:
        """Encode the FPD file format to a file-like object.

        Arguments:
            fp:
                The file-like object in binary mode that is pointing to a file that will
                contain the FMP data.

        Raises:
            FileFormatEncodeError:
                A character in the FPD file cannot be encoded to a FPD character entry
                because the character is not in the BMP (``U+0000`` to ``U+D7FF``).
        """
        logger.info("Encoding FPD character to file: %s", fp.name)

        for character in self.entries.inverse:
            while isinstance(character, int):
                character = self.entries[character]  # ruff: ignore[redefined-for-or-with-target]

            try:
                fp.write(character.encode())
            except UnicodeEncodeError as e:
                raise FileFormatEncodeError(
                    f"Character '{character}' cannot be encoded to FPD"
                ) from e

        logger.info("Completed encoding FPD character table to file: %s", fp.name)

    @classmethod
    def read_csv(cls, fp: TextIO) -> Fpd:
        """Read a formatted FPD character table from a CSV file.

        Arguments:
            fp:
                A file-like object in text mode that is pointing to a CSV file
                containing a list of characters and widths.

        Returns:
            A FPD character table.
        """
        logger.info("Reading FPD character table from CSV file %s", fp.name)

        character_table: OrderedBidict[int, int | FpdCharacter] = OrderedBidict()

        for i, entry in enumerate(get_csv_reader(fp)):
            code_point, width = entry.values()

            fpd_character = FpdCharacter(code_point, int(width, base=16))

            if (
                character_index := character_table.inverse.get(fpd_character, -1)
            ) != -1:
                while character_table.inverse.get(character_index, -1) != -1:
                    character_index = character_table.inverse.get(character_index, -1)

                character_table.put(i, character_index)
            else:
                character_table.put(i, fpd_character)

        logger.info("Completed reading FPD character table from CSV file: %s", fp.name)

        return cls(character_table)

    def write_csv(self, fp: TextIO) -> None:
        """Write the FPD character table to a file-like object pointing to a CSV file.

        Arguments:
            fp:
                The file-like object that is pointing to a file that will contain the
                FPD character table as a CSV file.
        """
        logger.info("Writing FPD character table to CSV file: %s", fp.name)

        csv_writer = csv.DictWriter(fp, CSV_TABLE_HEADER)

        csv_writer.writeheader()

        for character in self.entries.inverse:
            while isinstance(character, int):
                character = self.entries[character]  # ruff: ignore[redefined-for-or-with-target]

            csv_writer.writerow(
                attrs.asdict(
                    character,
                    value_serializer=lambda _, __, value: (
                        hex(value) if isinstance(value, int) else value
                    ),
                )
            )

        logger.info("Completed writing FPD character table to CSV file: %s", fp.name)
