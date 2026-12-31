# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Calendar Versioning](https://calver.org/) as of
July 23, 2025 (2025-07-23) where each number is the year, month, and day
respectively.

This project is still in development, expect **major breaking changes** over its
lifetime.

## Unreleased

## Added

- Logging support.
- Moved COMP decompression out of the CLI into the `lz11` module.
- `FileFormatEncodeError` and `FileFormatDecodeError` as an exception.

## Changed

- Revert splitting app commands into their own CLI programs.
- Rewrite documentation and docstring.
- Move exceptions into their respective modules.
- `FMP.encode()` now raises `FileFormatEncodeError`.
- Change the CLI entry point again.
- Hide the `base` module from the public as there is no "Base(File)Format".
- Mark `BitmapGraphics` as a 2D matrix.
- Fix the `columns` options as a required option for the convert commands.

## Removed

- Support for Python 3.12.

## 2026-12-20

### Added

- Support for 64-bit offsets for MTX file format.
- Support for the FNT file format.
- LZ11 compression algorithm for FNT.

### Changed

- Update dependencies.
- Split app commands into their own CLI programs.
- Make the output of programs as required arguments.
- Internal functions to raise exceptions if our expectations are somehow wrong.
- The encoding type for Unicode errors from USC-2 to UTF-16.
- Restructure types and exceptions, again.
- Graphics encode and decode methods into their own module.
- Let the user specify the number of columns for character tables.
- Moved types back to `typing.py`.
- Change from `pyright` to `pyrefly`.

### Removed

- Unneeded arguments that is leftover from Python 3.11.
- Types that hides the underlining dictionary type.
- Constants that are not really needed based on context.

## 2025-10-10

### Added

- Option to orient the FMP character graphics table in portrait or landscape.
- Exceptions when Unicode characters is unable to encode to FPD.
- Support for 3.14.

### Changed

- Use a CSV file instead of a Unicode text file for a human editable file format.
- Rewrite decoders to take in file-like objects instead of the entire file.
- Moved types back into formats instead being in a typing module.
- Convert non-black and white images instead of raising an exception.
- Use PNG as the default image format instead of BMP.
- Split the CLI into create and convert commands.

### Removed

- Methods that take in string paths to read and write files.
- Option to specify the maximum width for FMP character graphics table.
- Support for Python 3.10 and 3.11.
- The ability to run the tools using runpy or `python -m`.

## 2025.8.2

### Changed

- Moved sample data for tests into their own files.
- Using an ordered bidirectional dictionary for FPD.
- Allow duplicate entries in the FPD by mapping indexes to indexes.

## 2025.7.30

### Changed

- `typing_extensions` to be a runtime dependency.

## 2025.7.29

### Added

- Documentation site at <https://wushenrong.github.io/legacy-puyo-tools/>.

### Changed

- Restructure project again for better documentation.
- The code of conduct to 3.0 of the Contributor Covenant.
- Contributing guidelines for this project.
- The license expression again.

## 2025.07.24

### Added

- Conversion support for the FMP file format.

### Changed

- Simplified file handling by taking in both a path and file-like object.
- Renamed encode, decode, read, and write functions.
- Change from MIT to (MIT AND MIT-0) for license expression.
- Switch to calendar versioning.
- Use a bidirectional dictionary instead of a list for the FPD file format.

### Removed

- Python 3.9 support following [Pallets](https://palletsprojects.com/).

## 0.3.0 - 2025-07-19

### Added

- Tox for testing project to test multiple python environments locally.

### Changed

- Use `StringIO` for converting MTX to XML.
- Reading MTX character entries correctly.
- Read from file methods to read from path for MTX.

### Removed

- Pretty printing when converting MTX to XML.
- Support for 64-bit MTX file format that are on Switch, PS4, Xbox One, and PC.

## 0.2.0 - 2025-07-18

### Added

- A way to run the project using `runpy` or `python -m legacy_puyo_tools`.
- Testing infrastructure to avoid regressions.
- Tests for the `fpd` module.
- Custom `__str__` functions to avoid re-encoding.

### Changed

- Backport project to Python 3.9+ to follow Debian LTS.
- Take in strings and Path-Like objects for path arguments.
- `main` to `app` for the command line interface.

## 0.1.0 - 2025-07-16

### Added

- Installation, usage, and supported games sections in README.md.
- Information about the FMP file format (#2).

### Changed

- Rewrite the command line interface to use [`cloup`] instead of `argparse`.
- Update formats.md with current support progress.

[`cloup`]: https://cloup.readthedocs.io

## 0.0.1 - 2025-07-15

### Added

- Basic extraction support for the MTX file format.
- Full conversion support for the FPD file format.
