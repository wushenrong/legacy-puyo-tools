# The FNT file format

FNT is a file format that is used by Puyo Puyo!! 20th Anniversary to store
characters used by the game and can optionally contain graphical data for each
character. It is essentially the [FMP](./fmp) and [FPD](./fpd) file formats combined
into one file format.

FNT has three separate variants for the Nintendo DS, Nintendo Wii, and
the PlayStation Portable.

## FNT Header

All FNT files starts with the FNT header and all multi-byte values in the header
are stored in little-endian byte order. All length fields count the length in
bytes.

:::{list-table}

-   - Offset (bytes)
    - Size (bytes)
    - Description
-   - 0
    - 4
    - Magic Number - must be `46 4E 54 00` (`FNT\0`)
-   - 4
    - 4
    - Height of the character graphics (H)
-   - 8
    - 4
    - Width of the character graphics (W)
-   - 12
    - 4
    - Number of character entries

:::

This is immediately followed by the FNT character table.

It can be expressed in the following C struct:

```c
struct FntHeader {
    const char magic_number[4] = { 'F', 'N', 'T', '\0' };
    uint32_t font_height;
    uint32_t font_width;
    uint32_t number_of_entries;
};
```

## FNT Character Table

The FNT character table is composed of FNT character entries where each entry is
specified as follows:

:::{list-table} FNT Character Entry

-   - Offset (bytes)
    - Size (bytes)
    - Description
-   - 0
    - 2
    - Unicode Scalar Value in UTF-16 little-endian from `U+0000` to `U+D7FF`
-   - 2
    - 2
    - Width of the character, only used in the Nintendo DS variant
-   -   4
    -   (H * W) / 2
    -   Optional character graphics data, uses the same bitmap format as the
        [FMP file format](./fmp).

:::

Due to the character itself can only be stored in two bytes, the FNT character
entry only stores characters that are in the Basic Multilingual Plane.

:::{note} Pedantically the encoding can be considered the older UCS-2 encoding.
:::

It can be expressed in the following C struct:

```c
struct FntEntry {
    char16_t character;
    uint16_t width;
    // This only exists in the NDS version of Puyo Puyo!! 20th Anniversary
    unsigned char /* uint8_t */ graphic[FONT_WIDTH * FONT_HEIGHT / 2];
};
```

## FNT Variants

The FNT file format can have an optional header or footer to identify each
variant.

### Nintendo DS Variant

The FNT file for the Nintendo DS version of Puyo Puyo!! 20th Anniversary
contains an additional header after the FNT header that starts with bytes
`0xE0 0x03 0xFF 0x7F 0xC6 0x18` followed by 26 `00`'s, before the FNT character
table.

```c
struct FntNDS {
    struct FntHeader header;
    const unsigned char /* uint8_t */ nds_header[32] = {
        0xe0, 0x03, 0xff, 0x7f, 0xc6, 0x18, 0x00,
        0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
        0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
        0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00
    };
    struct FntEntry entries[number_of_entries];
};
```

### Nintendo Wii Variant

The FNT file for the Nintendo Wii version of Puyo Puyo!! 20th Anniversary
contains an optional footer where the magic number `GCIX` or `GVRT` is appended
at the end of the FNT character table.

```c
struct FntWII {
    struct FntHeader header;
    struct FntEntry entries[number_of_entries];
    const char wii_identification[4] = {
        'G', 'C', 'I', 'X' // or 'G', 'V', 'R', 'T'
    };
};
```

### PlayStation Portable Variant

The FNT file for the PlayStation Portable version of Puyo Puyo!! 20th
Anniversary contains an optional footer where the magic number `MIG.00.1PSP`
is appended at the end of the FNT character table.

```c
struct FntPSP {
    struct FntHeader fnt_header;
    struct FntEntry entries[number_of_entries];
    const char psp_identification[11] = {
        'M','I','G','.','0','0','.','1','P','S','P'
    };
};
```
