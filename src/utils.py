import logging
import os
from datetime import datetime

def setup_logging():
    """Setup logging configuration"""
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(log_dir, f"scraper_{timestamp}.log")
    
    logging.basicConfig( # Calls Python's built-in basicConfig method from the logging module
        level=logging.INFO,  # Only show important messages
        format='%(asctime)s - %(levelname)s - %(message)s', # Make messages look nice
        handlers=[
            logging.FileHandler(log_file), # Write logs to a FILE
            logging.StreamHandler() # Shows logs in your terminal/command prompt
        ]
    )
    return logging.getLogger(__name__) # Returns a named logger