from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple
import math

class WeatherParser:
    """Parses and processes weather data from API responses"""
    WEATHER_ICONS = {
        '01d': '☀️',  # clear sky day
        '01n': '🌙',  # clear sky night
        '02d': '⛅',  # few clouds day
        '02n': '☁️',  # few clouds night
        '03d': '☁️',  # scattered clouds
        '03n': '☁️',
        '04d': '☁️',  # broken clouds
        '04n': '☁️',
        '09d': '🌧️',  # shower rain
        '09n': '🌧️',
        '10d': '🌦️',  # rain day
        '10n': '🌧️',  # rain night
        '11d': '⛈️',  # thunderstorm
        '11n': '⛈️',
        '13d': '❄️',  # snow
        '13n': '❄️',
        '50d': '🌫️',  # mist
        '50n': '🌫️'
    }

    @staticmethod
    def kelvin_to_celsius(kelvin: float) -> float:
        """Convert Kelvin to Celsius"""
        return round(kelvin - 273.15, 1)

    @staticmethod
    def kelvin_to_fahrenheit(kelvin: float) -> float:
        """Convert Kelvin to Fahrenheit"""
        return round((kelvin - 273.15) * 9/5 + 32, 1)

    @staticmethod
    def celsius_to_fahrenheit(celsius: float) -> float:
        """Convert Celsius to Fahrenheit"""
        return round(celsius * 9/5 + 32, 1)

    @staticmethod
    def fahrenheit_to_celsius(fahrenheit: float) -> float:
        """Convert Fahrenheit to Celsius"""
        return round((fahrenheit - 32) * 5/9, 1)

    @staticmethod
    def convert_temperature(temp: float, from_unit: str, to_unit: str) -> float:
        """Convert temperature between units"""
        if from_unit == to_unit:
            return temp

        if from_unit == 'metric' and to_unit == 'imperial':
            return WeatherParser.celsius_to_fahrenheit(temp)
        elif from_unit == 'imperial' and to_unit == 'metric':
            return WeatherParser.fahrenheit_to_celsius(temp)
        else:
            return temp

    @staticmethod
    def format_datetime(timestamp: int, timezone_offset: int = 0) -> str:
        """Format Unix timestamp to readable datetime"""
        dt = datetime.fromtimestamp(timestamp + timezone_offset)
        return dt.strftime('%Y-%m-%d %H:%M:%S')

    @staticmethod
    def format_time(timestamp: int, timezone_offset: int = 0) -> str:
        """Format Unix timestamp to time only"""
        dt = datetime.fromtimestamp(timestamp + timezone_offset)
        return dt.strftime('%H:%M')

    @staticmethod
    def get_weather_icon(icon_code: str) -> str:
        """Get weather icon for condition"""
        return WeatherParser.WEATHER_ICONS.get(icon_code, '❓')

    @staticmethod
    def parse_current_weather(data: Dict, units: str = 'metric') -> Dict:
        """Parse current weather data"""
        if not data:
            return None

        main = data.get('main', {})
        weather = data.get('weather', [{}])[0]
        wind = data.get('wind', {})
        sys = data.get('sys', {})

        # Temperature conversion
        temp = main.get('temp', 0)
        feels_like = main.get('feels_like', 0)

        if units == 'imperial':
            temp = WeatherParser.celsius_to_fahrenheit(temp)
            feels_like = WeatherParser.celsius_to_fahrenheit(feels_like)
            temp_unit = '°F'
            wind_unit = 'mph'
        else:
            temp_unit = '°C'
            wind_unit = 'km/h'

        return {
            'location': f"{data.get('name', 'Unknown')}, {sys.get('country', '')}",
            'temperature': temp,
            'feels_like': feels_like,
            'temp_unit': temp_unit,
            'condition': weather.get('description', 'Unknown').title(),
            'icon': WeatherParser.get_weather_icon(weather.get('icon', '')),
            'humidity': main.get('humidity', 0),
            'wind_speed': wind.get('speed', 0),
            'wind_unit': wind_unit,
            'wind_direction': WeatherParser._get_wind_direction(wind.get('deg', 0)),
            'pressure': main.get('pressure', 0),
            'visibility': data.get('visibility', 0) / 1000,  # Convert to km
            'sunrise': WeatherParser.format_time(sys.get('sunrise', 0), data.get('timezone', 0)),
            'sunset': WeatherParser.format_time(sys.get('sunset', 0), data.get('timezone', 0)),
            'last_updated': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }

    @staticmethod
    def parse_forecast(data: Dict, units: str = 'metric') -> List[Dict]:
        """Parse forecast data"""
        if not data or 'list' not in data:
            return []

        forecast_list = []
        daily_forecasts = {}

        for item in data['list']:
            dt = datetime.fromtimestamp(item['dt'])
            date_key = dt.strftime('%Y-%m-%d')

            if date_key not in daily_forecasts:
                daily_forecasts[date_key] = {
                    'date': dt,
                    'temps': [],
                    'conditions': [],
                    'humidity': []
                }

            main = item['main']
            weather = item['weather'][0]

            temp = main['temp']
            if units == 'imperial':
                temp = WeatherParser.celsius_to_fahrenheit(temp)

            daily_forecasts[date_key]['temps'].append(temp)
            daily_forecasts[date_key]['conditions'].append(weather['description'])
            daily_forecasts[date_key]['humidity'].append(main['humidity'])

        # Process daily summaries
        for date_key, day_data in daily_forecasts.items():
            temps = day_data['temps']
            conditions = day_data['conditions']

            # Get most common condition
            condition = max(set(conditions), key=conditions.count).title()
            icon = WeatherParser._get_forecast_icon(conditions)

            forecast_list.append({
                'date': day_data['date'].strftime('%a %d %b'),
                'temp_min': min(temps),
                'temp_max': max(temps),
                'condition': condition,
                'icon': icon,
                'humidity': round(sum(day_data['humidity']) / len(day_data['humidity']))
            })

        return forecast_list[:5]  # Return 5-day forecast

    @staticmethod
    def _get_wind_direction(degrees: float) -> str:
        """Convert wind degrees to direction"""
        directions = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE',
                     'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW']
        index = round(degrees / 22.5) % 16
        return directions[index]

    @staticmethod
    def _get_forecast_icon(conditions: List[str]) -> str:
        """Get representative icon for forecast conditions"""
        # Simple logic: prioritize rain > snow > clouds > clear
        if any('rain' in c.lower() for c in conditions):
            return '🌧️'
        elif any('snow' in c.lower() for c in conditions):
            return '❄️'
        elif any('cloud' in c.lower() for c in conditions):
            return '☁️'
        elif any('clear' in c.lower() for c in conditions):
            return '☀️'
        else:
            return '⛅'
