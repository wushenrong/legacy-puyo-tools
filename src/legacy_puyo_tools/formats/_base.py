# SPDX-FileCopyrightText: 2021 Nick Woronekin
# SPDX-FileCopyrightText: 2025 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""A base class that defines what is required to convert and create a format."""

from __future__ import annotations

from abc import abstractmethod
from typing import BinaryIO, Protocol


class FileFormat(Protocol):
    """A file format with encoding and decoding support."""

    @classmethod
    @abstractmethod
    def decode(cls, fp: BinaryIO) -> FileFormat:
        """Decode the implemented file format from a file-like object.

        Arguments:
            fp: A file-like object in binary mode containing data that follows the
                implemented file format.

        Returns:
            The object representation of the implemented file format.
        """
        raise NotImplementedError

    @abstractmethod
    def encode(self, fp: BinaryIO) -> None:
        """Encode the implemented file format to to a file-like object.

        Arguments:
            fp:
                A file-like object in binary mode that the implemented file
                format will be encoded to.
        """
        raise NotImplementedError


class CharacterTable(Protocol):
    """A character table."""

    def __getitem__(self, index: int) -> str:
        """Return a character from the character table by index."""
        raise NotImplementedError

    def __str__(self) -> str:
        """Return all of the characters in the character table as a string."""
        raise NotImplementedError


class FileFormatError(Exception):
    """The data given does not conform to a file format."""


class FileFormatDecodeError(FileFormatError):
    """The file that is being decoded does not conform to the implemented file format."""


class FileFormatEncodeError(FileFormatError):
    """The format that is being being encoded cannot conform to the implemented file format."""
