# The FPD File Format

FPD is a file format that is mainly used by the Nintendo DS versions of Puyo
Puyo! 15th Anniversary and Puyo Puyo 7 to store characters used by the games.

The FPD file only contains the FPD character table that is composed of FPD
character entries, where each entry is specified as follows:

:::{list-table} FPD Character Entry

-   - Offset (bytes)
    - Size (bytes)
    - Description
-   - 0
    - 2
    - Unicode Scalar Value in UTF-16 little-endian from `U+0000` to `U+D7FF`
-   - 2
    - 1
    - Width of the character

:::

:::{warning} If there are multiple entries that maps to the same code point in
the FPD file, then all other entries will be eventually be mapped to the first
entry in the ordered bidirectional dictionary.

This will lead to the loss of accuracy if the character graphics in the FMP file
are different for the duplicate entries.
:::

Due to the character itself can only be stored in two bytes, the FPD character
entry only stores characters that are in the Basic Multilingual Plane.

:::{note} Pedantically the encoding can be considered the older UCS-2 encoding.
:::

It can be expressed as the following C structs:

```c
struct FpdEntry {
    char16_t character;
    uint8_t width;
};

struct Fpd {
    struct FpdEntry entries[NUMBER_OF_ENTRIES];
};
```
