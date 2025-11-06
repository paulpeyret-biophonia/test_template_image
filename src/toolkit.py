#toolkit.py

import logging
from datetime import datetime
import os

def setup_logging() -> str :
    """Initialize logging

    :return: Path to the log file created.
    """
    # get timestamp formated as YYYY-MM-DD_HH-MM-SS

    timestamp_str = datetime.now().strftime("%Y%m%d_%H%M%S")
    os.makedirs("logs", exist_ok=True)
    log_file_path = f"logs/{timestamp_str}.log"
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s",
        handlers=[
            logging.FileHandler(log_file_path),
            logging.StreamHandler()
        ]
    )
    return log_file_path