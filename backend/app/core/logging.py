import logging
import sys
from pathlib import Path
from app.core.config import settings

def setup_logging():
    log_format = logging.Formatter(settings.LOG_FORMAT)
    
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, settings.LOG_LEVEL))
    
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(log_format)
    root_logger.addHandler(console_handler)
    
    logs_dir = Path("logs")
    logs_dir.mkdir(exist_ok=True)
    
    file_handler = logging.FileHandler(logs_dir / "app.log")
    file_handler.setFormatter(log_format)
    root_logger.addHandler(file_handler)
    
    return root_logger

logger = setup_logging()
