# Usage

:::{todo} Create a more comprehensive usage page.
:::

Make sure you have the latest version of `legacy-puyo-tools`, since the
`2026.12.20` release, the command line interface has changed.

## Convert

All commands that convert a format are prefixed with `convert-` followed by the
format you want to convert.

Example: Converting a `mtx` file to an editable XML file using a `fpd` file.

```bash
convert-mtx --fpd puyo14.fpd custom_als.mtx als.xml
```

## Create

All commands that create a format are prefixed with `create-` followed by the
format you want to create.

Example: Create a `fpd` file from a UTF-16 little-endian encoded text file.

```bash
create-fpd puyo14.txt puyo14.fpd
```

You can use the `--help` flag to see what options are available.
