# SPDX-FileCopyrightText: 2026 Samuel Wu
#
# SPDX-License-Identifier: MIT

import logging.config
import tempfile
from pathlib import Path

LOG_FILE_PATH = Path(tempfile.gettempdir()) / "legacy-puyo-tool.log"

LOGGING = {
    "disable_existing_loggers": False,
    "formatters": {
        "simple": {"format": "%(levelname)s: %(message)s"},
        "verbose": {
            "format": "[%(asctime)s] [%(module)s/%(funcName)s/%(levelname)s]: %(message)s"
        },
    },
    "handlers": {
        "file": {
            "backupCount": 3,
            "class": "logging.handlers.RotatingFileHandler",
            "filename": LOG_FILE_PATH,
            "formatter": "verbose",
            "level": "DEBUG",
            "mode": "w",
        },
        "stderr": {
            "class": "logging.StreamHandler",
            "formatter": "simple",
            "stream": "ext://sys.stderr",
            "level": "WARNING",
        },
    },
    "loggers": {"root": {"handlers": ["stderr", "file"], "level": "DEBUG"}},
    "version": 1,
}


def setup_logger() -> None:
    """Setup up logging for the CLI."""
    logging.config.dictConfig(LOGGING)
