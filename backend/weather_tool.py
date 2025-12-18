import requests
import os
from typing import Dict, Any
from langchain.tools import BaseTool
from pydantic import Field
import logging

logger = logging.getLogger(__name__)

class WeatherTool(BaseTool):
    name: str = "weather"
    description: str = """
    Use this tool to get current weather information for any city.
    Input should be a city name (e.g., "Pune", "London", "New York").
    Returns temperature, weather description, humidity, and other relevant weather data.
    """
    
    def _run(self, city: str) -> str:
        """Execute the weather tool."""
        try:
            api_key = os.getenv("OPENWEATHER_API_KEY")
            if not api_key:
                return "Error: OpenWeather API key not configured. Please set OPENWEATHER_API_KEY environment variable."
            
            base_url = "https://api.openweathermap.org/data/2.5/weather"
            
            # Make API request
            params = {
                'q': city,
                'appid': api_key,
                'units': 'metric'  # Get temperature in Celsius
            }
            
            response = requests.get(base_url, params=params)
            response.raise_for_status()
            
            data = response.json()
            
            # Extract relevant weather information
            temperature = data['main']['temp']
            feels_like = data['main']['feels_like']
            humidity = data['main']['humidity']
            description = data['weather'][0]['description']
            city_name = data['name']
            country = data['sys']['country']
            
            # Format response
            weather_info = f"""Weather in {city_name}, {country}:
🌡️ Temperature: {temperature}°C (feels like {feels_like}°C)
☁️ Conditions: {description.title()}
💧 Humidity: {humidity}%
"""
            
            return weather_info
            
        except requests.exceptions.RequestException as e:
            logger.error(f"API request failed: {e}")
            return f"Error: Could not fetch weather data for {city}. Please check the city name and try again."
        except KeyError as e:
            logger.error(f"Unexpected API response format: {e}")
            return f"Error: Unexpected weather data format received for {city}."
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            return f"Error: An unexpected occurred while fetching weather for {city}."
    
    async def _arun(self, city: str) -> str:
        """Async version of the tool."""
        return self._run(city)
