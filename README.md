# 🌤️ Weather Dashboard

A comprehensive command-line weather application that fetches current weather, forecasts, and historical data from the OpenWeatherMap API. Features a user-friendly interface with multiple views, customization options, and robust error handling.

## ✨ Features

- **Real-time Weather Data**: Get current weather conditions for any city worldwide
- **5-Day Forecast**: Detailed weather predictions with daily summaries
- **Weather Details**: Temperature, humidity, wind speed, conditions, pressure, visibility
- **City Search**: Search functionality with support for city names and country codes
- **Unit Conversion**: Toggle between Celsius (°C) and Fahrenheit (°F)
- **Smart Caching**: Reduces API calls and improves performance
- **Error Handling**: Comprehensive error handling for network issues and API failures
- **Colorful CLI**: Beautiful terminal interface with weather icons and color coding
- **Modular Design**: Clean, maintainable code structure

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- OpenWeatherMap API key (free tier available)

### Installation

1. **Clone or download the project files**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your API key:**
   - Copy `.env.example` to `.env`
   - Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
   - Add your API key to the `.env` file:
     ```
     WEATHER_API_KEY=your_actual_api_key_here
     ```

4. **Run the application:**
   ```bash
   python weatherDashboard.py
   ```

## 📖 Usage

### Commands

- `help` - Display available commands
- `refresh` - Update weather data
- `search CITY` - Search for a different city (e.g., `search London` or `search New York, US`)
- `units` - Toggle between Celsius and Fahrenheit
- `quit` - Exit the application

### Example Usage

```
🌤️  WEATHER DASHBOARD
======================

📍 Current Location: London, GB
🕐 Last Updated: 2024-01-25 10:15:00

Current Weather:
───────────────
Temperature:   8°C (Feels like: 5°C)
Conditions:    Light rain 🌧️
Humidity:      87%
Wind:          22 km/h from SW
Pressure:      1009 hPa
Visibility:    8 km
Sunrise:       07:45
Sunset:        16:30

5-Day Forecast:
──────────────
Thu 25 Jan:  🌧️   9°C / 6°C  (Humidity: 85%)
Fri 26 Jan:  ☁️   8°C / 4°C   (Humidity: 78%)
Sat 27 Jan:  ⛅   7°C / 3°C   (Humidity: 75%)
Sun 28 Jan:  ☀️   9°C / 4°C   (Humidity: 70%)
Mon 29 Jan:  ☀️  10°C / 5°C   (Humidity: 68%)

API Status: Using cached data (5 minutes old)
Type 'refresh' to update, 'search' for new city, or 'quit' to exit:
```

## 🏗️ Project Structure

```
weather-dashboard/
├── weatherDashboard.py      # Main application entry point
├── weather_api.py          # API client with caching and error handling
├── weather_parser.py       # Data processing and unit conversion
├── weather_display.py      # CLI display formatting and colors
├── config.py               # Configuration management
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables (API key)
├── .env.example           # Environment template
├── README.md              # This documentation
├── TODO.md                # Development progress tracker
└── data/
    └── cache/             # Cached API responses
```

## 🔧 Configuration

### Environment Variables

- `WEATHER_API_KEY`: Your OpenWeatherMap API key (required)
- `WEATHER_API_BASE_URL`: API base URL (optional, defaults to OpenWeatherMap)

### Application Settings

- Default city: London
- Default units: Celsius
- Cache duration: 10 minutes
- Request timeout: 10 seconds

## 🛠️ Technical Details

### API Integration

- Uses OpenWeatherMap API (free tier)
- Implements request caching to minimize API calls
- Handles rate limiting and error responses
- Supports both current weather and forecast endpoints

### Data Processing

- Parses JSON responses into structured data
- Converts temperatures between Celsius and Fahrenheit
- Formats dates, times, and weather conditions
- Maps weather icons to Unicode symbols

### CLI Interface

- Interactive command-line interface
- Color-coded output with ANSI escape codes
- Responsive design for different terminal sizes
- Graceful error handling and user feedback

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Weather data provided by [OpenWeatherMap](https://openweathermap.org/)
- Icons and symbols from Unicode standard
- Color scheme inspired by various terminal applications

## 🐛 Troubleshooting

### Common Issues

1. **"Invalid API key" error**
   - Verify your API key in the `.env` file
   - Check if your API key is active and has proper permissions

2. **"City not found" error**
   - Try different city name formats (e.g., "New York, US")
   - Check spelling and country codes

3. **Network connection errors**
   - Verify internet connectivity
   - Check firewall settings
   - Try again later (API might be temporarily unavailable)

4. **Module import errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

### Getting Help

If you encounter issues not covered here, please check:
- OpenWeatherMap API documentation
- Python requests library documentation
- Project issues on GitHub

## 🚀 Future Enhancements

- Weather alerts and warnings
- Historical weather data
- IP-based location detection
- Weather data export to CSV
- Weather comparison between cities
- Favorite cities feature
- GUI version
- Multi-language support
