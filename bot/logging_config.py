import os
import logging
from logging.handlers import RotatingFileHandler

def setup_logging(log_level: int = logging.INFO) -> None:
    """
    Configure application logging to write to a rotating file and console.
    
    Args:
        log_level: The logging level to use (e.g., logging.INFO).
    """
    log_dir = "logs"
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        
    log_file = os.path.join(log_dir, "bot.log")
    
    # Formatter for log messages
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    
    # Rotating file handler (max 5 MB per file, keep 3 backups)
    file_handler = RotatingFileHandler(
        log_file, maxBytes=5 * 1024 * 1024, backupCount=3
    )
    file_handler.setFormatter(formatter)
    file_handler.setLevel(log_level)
    
    # Console handler for critical errors that might need immediate visibility
    # Note: Rich is used for standard CLI output, so this console handler
    # is mostly for fallback or unhandled exception reporting.
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.ERROR)
    
    # Configure root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)
    
    # Remove existing handlers to avoid duplicates if called multiple times
    if root_logger.hasHandlers():
        root_logger.handlers.clear()
        
    root_logger.addHandler(file_handler)
    root_logger.addHandler(console_handler)
    
    # Reduce verbosity of some third-party libraries if necessary
    logging.getLogger("urllib3").setLevel(logging.WARNING)
