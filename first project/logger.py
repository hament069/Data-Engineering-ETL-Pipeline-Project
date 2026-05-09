import logging
import os
from config import LOG_DIR

# ensure log folder exists
os.makedirs(LOG_DIR, exist_ok=True)

# log file path
LOG_FILE_PATH = os.path.join(LOG_DIR, "pipeline.log")

# configure logging
logging.basicConfig(
    filename=LOG_FILE_PATH,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)

# reusable logger
def get_logger(name=__name__):
    return logging.getLogger(name)