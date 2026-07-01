"""
=========================================================
Project Logger
=========================================================

Centralized logging configuration for the Redrob AI
Candidate Ranking System.

Author: Team Redrob
"""

import logging
import os


LOG_DIR = "logs"
LOG_FILE = "redrob.log"


def get_logger(name: str) -> logging.Logger:
    """
    Creates and returns a configured logger.
    """

    os.makedirs(LOG_DIR, exist_ok=True)

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "[%(asctime)s] %(levelname)s - %(name)s - %(message)s",
        "%Y-%m-%d %H:%M:%S"
    )

    # File Logger
    file_handler = logging.FileHandler(
        os.path.join(LOG_DIR, LOG_FILE)
    )

    file_handler.setFormatter(formatter)

    # Console Logger
    console_handler = logging.StreamHandler()

    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger