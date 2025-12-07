import configparser
import os

def load_config():
    """Load configuration from config.ini file"""
    config = configparser.ConfigParser()
    
    # Read config file
    config.read('config.ini')
    
    # Get settings with defaults
    settings = {
        # Scraper Settings
        'BASE_URL': config.get('ScraperSettings', 'base_url', fallback='https://books.toscrape.com/'),
        'REQUEST_DELAY': config.getfloat('ScraperSettings', 'request_delay', fallback=1.0),
        'TIMEOUT': config.getint('ScraperSettings', 'timeout', fallback=10),
        'MAX_PAGES': config.getint('ScraperSettings', 'max_pages', fallback=0),
        
        # Output Settings
        'OUTPUT_FORMAT': config.get('OutputSettings', 'output_format', fallback='csv'),
        'OUTPUT_DIR': config.get('OutputSettings', 'output_dir', fallback='data'),
        'INCLUDE_TIMESTAMP': config.getboolean('OutputSettings', 'include_timestamp', fallback=True),
        
        # User Agent
        'USER_AGENT': config.get('UserAgent', 'user_agent', fallback='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
    }
    
    return settings

def get_headers():
    """Get headers from config"""
    config = load_config()
    return {
        "User-Agent": config['USER_AGENT']
    }