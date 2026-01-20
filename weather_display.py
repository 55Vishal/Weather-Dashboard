import os
import platform
from typing import Dict, List, Optional

class WeatherDisplay:
    """Handles all display formatting for the Weather Dashboard"""

    # ANSI color codes
    COLORS = {
        'reset': '\033[0m',
        'bold': '\033[1m',
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'magenta': '\033[95m',
        'cyan': '\033[96m',
        'white': '\033[97m',
        'bright_blue': '\033[94;1m',
        'bright_green': '\033[92;1m',
        'bright_yellow': '\033[93;1m',
    }

    def __init__(self):
        """Initialize display settings"""
        self.use_colors = self._supports_colors()

    def _supports_colors(self) -> bool:
        """Check if terminal supports colors"""
        # Check for Windows
        if platform.system() == 'Windows':
            try:
                import colorama
                colorama.init()
                return True
            except ImportError:
                return False
        # Check for Unix-like systems
        return hasattr(os.sys.stdout, 'isatty') and os.sys.stdout.isatty()

    def _colorize(self, text: str, color: str) -> str:
        """Apply color to text if colors are supported"""
        if self.use_colors and color in self.COLORS:
            return f"{self.COLORS[color]}{text}{self.COLORS['reset']}"
        return text

    def clear_screen(self):
        """Clear the terminal screen"""
        if platform.system() == 'Windows':
            os.system('cls')
        else:
            os.system('clear')

    def display_header(self):
        """Display application header"""
        header = """
🌤️  WEATHER DASHBOARD
======================
"""
        print(self._colorize(header, 'bright_blue'))

    def display_current_weather(self, weather_data: Optional[Dict], units: str):
        """Display current weather information"""
        if not weather_data:
            print(self._colorize("❌ No weather data available", 'red'))
            return

        unit_symbol = '°F' if units == 'imperial' else '°C'

        print(f"📍 {self._colorize('Current Location:', 'bold')} {weather_data['location']}")
        print(f"🕐 {self._colorize('Last Updated:', 'bold')} {weather_data['last_updated']}")
        print()
        print(self._colorize("Current Weather:", 'bold'))
        print("─" * 20)

        temp_color = self._get_temperature_color(weather_data['temperature'])
        print(f"Temperature:   {self._colorize(f'{weather_data['temperature']:.1f}{unit_symbol}', temp_color)} "
              f"(Feels like: {weather_data['feels_like']:.1f}{unit_symbol})")
        print(f"Conditions:    {weather_data['icon']} {weather_data['condition']}")
        print(f"Humidity:      {weather_data['humidity']}%")
        print(f"Wind:          {weather_data['wind_speed']} {weather_data['wind_unit']} from {weather_data['wind_direction']}")
        print(f"Pressure:      {weather_data['pressure']} hPa")
        print(f"Visibility:    {weather_data['visibility']:.1f} km")
        print(f"Sunrise:       {weather_data['sunrise']}")
        print(f"Sunset:        {weather_data['sunset']}")
        print()

    def display_forecast(self, forecast_data: List[Dict], units: str):
        """Display 5-day weather forecast"""
        if not forecast_data:
            print(self._colorize("❌ No forecast data available", 'red'))
            return

        unit_symbol = '°F' if units == 'imperial' else '°C'

        print(self._colorize("5-Day Forecast:", 'bold'))
        print("─" * 18)

        for day in forecast_data:
            temp_color = self._get_temperature_color(day['temp_max'])
            print(f"{day['date']}:  {day['icon']}   "
                  f"{self._colorize(f'{day['temp_max']:.1f}{unit_symbol}', temp_color)} / "
                  f"{self._colorize(f'{day['temp_min']:.1f}{unit_symbol}', temp_color)}  "
                  f"(Humidity: {day['humidity']}%)")
        print()

    def display_api_status(self, is_cached: bool, cache_age: int):
        """Display API status information"""
        if is_cached:
            status = f"Using cached data ({cache_age} seconds old)"
            print(f"API Status: {self._colorize(status, 'yellow')}")
        else:
            print(f"API Status: {self._colorize('Live data', 'green')}")

        print(self._colorize("Type 'refresh' to update, 'search' for new city, or 'quit' to exit.", 'cyan'))
        print()

    def display_menu(self):
        """Display help menu"""
        menu = """
📋 Available Commands:
─────────────────────
help        - Show this help menu
refresh     - Refresh weather data
search CITY - Search for a different city
units       - Toggle between Celsius/Fahrenheit
quit        - Exit the application

Examples:
search London
search New York, US
"""
        print(self._colorize(menu, 'cyan'))

    def display_loading(self, message: str):
        """Display loading message"""
        print(f"⏳ {self._colorize(message, 'yellow')}")

    def display_success(self, message: str):
        """Display success message"""
        print(f"✅ {self._colorize(message, 'green')}")

    def display_error(self, message: str):
        """Display error message"""
        print(f"❌ {self._colorize(message, 'red')}")

    def prompt_input(self, prompt: str) -> str:
        """Get user input with colored prompt"""
        colored_prompt = self._colorize(prompt, 'bright_green')
        try:
            return input(colored_prompt).strip()
        except KeyboardInterrupt:
            return 'quit'
        except EOFError:
            return 'quit'

    def _get_temperature_color(self, temperature: float) -> str:
        """Get color based on temperature"""
        if temperature < 0:
            return 'blue'
        elif temperature < 10:
            return 'cyan'
        elif temperature < 20:
            return 'yellow'
        elif temperature < 30:
            return 'bright_yellow'
        else:
            return 'red'

    def display_ascii_weather(self, condition: str, temperature: float):
        """Display ASCII art for weather conditions (optional enhancement)"""
        # This could be expanded with ASCII art for different weather conditions
        # For now, just return the condition
        return condition
