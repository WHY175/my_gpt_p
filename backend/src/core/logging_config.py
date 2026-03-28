import logging
import os
from datetime import datetime
from src.core.config import settings

def configure_logging():
    os.makedirs(settings.LOG_DIR, exist_ok=True)
    filename = os.path.join(settings.LOG_DIR, f"{datetime.now():%Y-%m-%d}.log")
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    root = logging.getLogger()
    if root.handlers:
        return
    root.setLevel(logging.INFO)

    file_handler = logging.FileHandler(filename, encoding="utf-8")
    file_handler.setFormatter(formatter)

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    root.addHandler(file_handler)
    root.addHandler(stream_handler)

    logging.getLogger("uvicorn.access").propagate = True
    logging.getLogger("uvicorn.error").propagate = True
