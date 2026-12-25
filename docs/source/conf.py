"""Configuration options for the Sphinx documentation builder."""

from sphinx_pyproject import SphinxConfig

config = SphinxConfig("../../pyproject.toml", globalns=globals())

project = config.name
author = config.name
release = config.version

intersphinx_mapping = {
    "python": ("https://docs.python.org/3/", None),
    "bidict": ("https://bidict.readthedocs.io/en/main/", None),
    "numpy": ("https://numpy.org/doc/stable/", None),
    "pillow": ("https://pillow.readthedocs.io/en/stable/", None),
}
