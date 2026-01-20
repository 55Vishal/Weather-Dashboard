import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Configuration settings for the Weather Dashboard"""

    WEATHER_API_KEY = os.getenv('WEATHER_API_KEY')
    WEATHER_API_BASE_URL = os.getenv('WEATHER_API_BASE_URL', 'http://api.openweathermap.org/data/2.5')

    CACHE_DIR = Path('data/cache')
    CACHE_DURATION = 600

    DEFAULT_UNITS = 'metric' 
    DEFAULT_CITY = 'London'

    @classmethod
    def validate_config(cls):
        """Validate that required configuration is present"""
        if not cls.WEATHER_API_KEY:
            raise ValueError("WEATHER_API_KEY environment variable is required. Please set it in your .env file.")
        return True
