# The FMP File Format

FMP is a file format that is used by the Nintendo DS versions of Puyo Puyo! 15th
Anniversary and Puyo Puyo 7 to store the graphical data of characters that are
listed in the [FPD file](./fpd). It stores 4 bits per pixel bitmap images that
are either 14x14 pixels (in puyo14.fmp and test.fmp) or 8x8 pixels
(in puyo8.fmp).

Although it uses a bit-depth that can encode 16 colors, the format is mainly
black and white with `0x0` and `0x1` encoding an off and on pixel respectively.
Each 4 bits is stored in little-endian where the least significant 4 bits is
store first before the most significant 4 bits in an 8 bits byte.

Pixels are stored row by row, in top-to-bottom and left-to-right order, and each
image is stored one after another. There are no headers or padding bytes in the
file.

It can be expressed in the following C struct:

```c
struct Fmp {
    unsigned char /* uint8_t */
    graphics[NUMBER_OF_ENTRIES][FONT_WIDTH * FONT_WIDTH / 2];
};
```
