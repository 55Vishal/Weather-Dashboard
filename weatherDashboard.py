"""
Weather Dashboard Application
A comprehensive command-line weather application with API integration.
"""

import sys
import time
from pathlib import Path
from typing import Optional, Dict, List

from config import Config
from weather_api import WeatherAPI
from weather_parser import WeatherParser
from weather_display import WeatherDisplay

class WeatherDashboard:
    """Main Weather Dashboard application class"""

    def __init__(self):
        """Initialize the weather dashboard"""
        try:
            Config.validate_config()
            self.config = Config()
            self.weather_api = WeatherAPI(
                api_key=self.config.WEATHER_API_KEY,
                base_url=self.config.WEATHER_API_BASE_URL
            )
            self.parser = WeatherParser()
            self.display = WeatherDisplay()

            # Application state
            self.current_city = self.config.DEFAULT_CITY
            self.units = self.config.DEFAULT_UNITS
            self.current_weather = None
            self.forecast = None
            self.last_update = 0

        except ValueError as e:
            self.display.display_error(str(e))
            self.display.display_error("Please set up your .env file with a valid API key.")
            sys.exit(1)

    def run(self):
        """Main application loop"""
        self.display.clear_screen()
        self.display.display_header()

        # Load initial weather data
        self.refresh_weather()
        self.display_weather()

        while True:
            try:
                # Get user command
                command = self.display.prompt_input("Enter command (type 'help' for options): ")

                if not command:
                    continue

                # Process command
                if command.lower() == 'quit':
                    self.display.display_success("Goodbye!")
                    break
                elif command.lower() == 'help':
                    self.display_menu()
                elif command.lower() == 'refresh':
                    self.refresh_weather()
                    self.display_weather()
                elif command.lower() == 'units':
                    self.toggle_units()
                    self.display_weather()
                elif command.startswith('search '):
                    city = command[7:].strip()
                    if city:
                        if self.search_city(city):
                            self.display_weather()
                    else:
                        self.display.display_error("Please specify a city name.")
                else:
                    self.display.display_error(f"Unknown command: {command}")
                    self.display.display_success("Type 'help' for available commands.")

            except KeyboardInterrupt:
                self.display.display_success("Goodbye!")
                break
            except Exception as e:
                self.display.display_error(f"An unexpected error occurred: {e}")

    def refresh_weather(self):
        """Refresh weather data for current city"""
        self.display.display_loading(f"Fetching weather for {self.current_city}...")

        # Get current weather
        current_data = self.weather_api.get_current_weather(self.current_city)
        if current_data:
            self.current_weather = self.parser.parse_current_weather(current_data, self.units)
        else:
            self.current_weather = None

        # Get forecast
        forecast_data = self.weather_api.get_forecast(self.current_city)
        if forecast_data:
            self.forecast = self.parser.parse_forecast(forecast_data, self.units)
        else:
            self.forecast = None

        self.last_update = time.time()

        if self.current_weather:
            self.display.display_success("Weather data updated successfully!")
        else:
            self.display.display_error("Failed to fetch weather data. Please check your internet connection and API key.")

    def display_weather(self):
        """Display current weather and forecast"""
        self.display.clear_screen()
        self.display.display_header()

        # Display weather data
        self.display.display_current_weather(self.current_weather, self.units)
        self.display.display_forecast(self.forecast, self.units)

        cache_age = int(time.time() - self.last_update)
        is_cached = cache_age > 0 and cache_age < self.config.CACHE_DURATION
        self.display.display_api_status(is_cached, cache_age)

    def display_menu(self):
        """Display help menu"""
        self.display.display_menu()

    def toggle_units(self):
        """Toggle between Celsius and Fahrenheit"""
        self.units = 'imperial' if self.units == 'metric' else 'metric'
        unit_name = "Fahrenheit (°F)" if self.units == 'imperial' else "Celsius (°C)"
        self.display.display_success(f"Temperature units changed to {unit_name}")

        # Re-parse data with new units
        if self.current_weather:
            # Need to re-fetch data since units are handled at API level
            self.refresh_weather()

    def search_city(self, city_query: str):
        """Search for a city and update current location"""
        self.display.display_loading(f"Searching for '{city_query}'...")

        # Try to get weather for the city
        weather_data = self.weather_api.get_current_weather(city_query)

        if weather_data:
            self.current_city = city_query
            self.refresh_weather()
            self.display.display_success(f"Switched to {self.current_city}")
        else:
            self.display.display_error(f"City '{city_query}' not found. Please check the spelling and try again.")

def main():
    """Application entry point"""
    try:
        dashboard = WeatherDashboard()
        dashboard.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
