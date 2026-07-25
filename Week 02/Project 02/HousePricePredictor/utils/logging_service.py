import logging
import os
from datetime import datetime

class LoggingService:
    @staticmethod
    def setup_logging():
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)
            
        log_file = os.path.join(log_dir, "application.log")
        
        import sys
        handlers = [logging.FileHandler(log_file)]
        if sys.stderr is not None:
            handlers.append(logging.StreamHandler())
            
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            handlers=handlers
        )
        
    @staticmethod
    def info(msg):
        logging.info(msg)
        
    @staticmethod
    def warning(msg):
        logging.warning(msg)
        
    @staticmethod
    def error(msg, exc_info=False):
        logging.error(msg, exc_info=exc_info)
