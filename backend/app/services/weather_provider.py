from __future__ import annotations

import urllib.parse
import urllib.request
import json
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class WeatherForecast:
    location: str
    summary: str
    temperature_c: float | None = None
    feels_like_c: float | None = None


class WeatherProvider(Protocol):
    def get_forecast(self, location: str) -> WeatherForecast:
        ...


class OpenMeteoWeatherProvider:
    def __init__(self, base_url: str = "https://api.open-meteo.com") -> None:
        self.base_url = base_url.rstrip("/")

    def get_forecast(self, location: str) -> WeatherForecast:
        latitude, longitude = self._resolve_coordinates(location)
        query = urllib.parse.urlencode(
            {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,apparent_temperature,weather_code",
                "timezone": "auto",
            }
        )
        url = f"{self.base_url}/v1/forecast?{query}"
        with urllib.request.urlopen(url, timeout=10) as response:
            if response.status != 200:
                raise RuntimeError(f"Weather API returned status {response.status}")
            payload = json.loads(response.read().decode("utf-8"))
            current = payload.get("current", {})
            return WeatherForecast(
                location=location,
                summary=self._format_summary(current),
                temperature_c=current.get("temperature_2m"),
                feels_like_c=current.get("apparent_temperature"),
            )

    def geocode_city(self, city_name: str) -> tuple[float, float, str]:
        query = urllib.parse.urlencode({"name": city_name, "count": 1, "language": "en", "format": "json"})
        url = f"{self.base_url}/v1/search?{query}"
        with urllib.request.urlopen(url, timeout=10) as response:
            if response.status != 200:
                raise RuntimeError(f"Geocoding API returned status {response.status}")
            payload = json.loads(response.read().decode("utf-8"))
            results = payload.get("results") or []
            if not results:
                raise ValueError(f"No locations found for '{city_name}'")
            result = results[0]
            return float(result["latitude"]), float(result["longitude"]), result.get("name", city_name)

    def _resolve_coordinates(self, location: str) -> tuple[float, float]:
        try:
            latitude_str, longitude_str = [part.strip() for part in location.split(",", 1)]
            return float(latitude_str), float(longitude_str)
        except Exception as exc:
            raise ValueError("Location must be provided as 'latitude,longitude'") from exc

    def _format_summary(self, current: dict[str, object]) -> str:
        temp = current.get("temperature_2m")
        feels_like = current.get("apparent_temperature")
        weather_code = current.get("weather_code")
        return f"Current weather: {temp}°C, feels like {feels_like}°C, code {weather_code}."
