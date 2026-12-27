# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

"""Exceptions for the compression module."""


class DecompressionError(Exception):
    """There was a error during decompression."""

    def __init__(self, message: str, algorithm: str) -> None:
        """Creates a new DecompressionError exception."""
        self.message = message
        self.algorithm = algorithm
        super().__init__(message)
