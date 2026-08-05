""" 
Logging utility functions for the explainable APR project. 

The logger writes messages both to the console and to a log file. 
This is useful for debugging and for keeping records of experiments.
"""

import logging 
from datetime import datetime

from explainable_apr.config.settings import LOG_DIR

def setup_logger(name: str = "explainable_apr") -> logging.Logger:
    """
    Create and configure a logger.

    Parameters
    ----------
    name:
        Name of the logger.

    Returns
    -------
    logging.Logger
        Configured logger instance.
    """

    "Make sure the log directory exists"
    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if this function is called again.
    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )
    
    # Terminal output
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    # Separate log file for each program run
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = LOG_DIR / f"run_{timestamp}.log"

    file_handler = logging.FileHandler(
        log_file,
        encoding="utf-8"
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    return logger

    