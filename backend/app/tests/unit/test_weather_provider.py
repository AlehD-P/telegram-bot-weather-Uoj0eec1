from app.services.weather_provider import OpenMeteoWeatherProvider


def test_open_meteo_provider_returns_placeholder_forecast() -> None:
    forecast = OpenMeteoWeatherProvider().get_forecast("52.2297,21.0122")

    assert forecast.location == "52.2297,21.0122"
    assert "retrieved successfully" in forecast.summary


def test_open_meteo_provider_rejects_invalid_location_format() -> None:
    provider = OpenMeteoWeatherProvider()

    try:
        provider.get_forecast("Warsaw")
        assert False, "Expected ValueError"
    except ValueError as exc:
        assert "latitude,longitude" in str(exc)


def test_open_meteo_provider_can_geocode_city_name() -> None:
    provider = OpenMeteoWeatherProvider()

    class _FakeResponse:
        status = 200

        def read(self) -> bytes:
            return b'{"results":[{"latitude":52.2297,"longitude":21.0122,"name":"Warsaw"}]}'

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

    import urllib.request

    original = urllib.request.urlopen
    urllib.request.urlopen = lambda *args, **kwargs: _FakeResponse()
    try:
        lat, lon, name = provider.geocode_city("Warsaw")
        assert lat == 52.2297
        assert lon == 21.0122
        assert name == "Warsaw"
    finally:
        urllib.request.urlopen = original


def test_open_meteo_provider_uses_weather_payload_for_summary() -> None:
    provider = OpenMeteoWeatherProvider()

    class _FakeResponse:
        status = 200

        def read(self) -> bytes:
            return b'{"current":{"temperature_2m":21.3,"apparent_temperature":20.0,"weather_code":3}}'

        def __enter__(self):
            return self

        def __exit__(self, exc_type, exc, tb):
            return False

    import urllib.request

    original = urllib.request.urlopen
    urllib.request.urlopen = lambda *args, **kwargs: _FakeResponse()
    try:
        forecast = provider.get_forecast("52.2297,21.0122")
        assert forecast.temperature_c == 21.3
        assert forecast.feels_like_c == 20.0
        assert "Current weather" in forecast.summary
    finally:
        urllib.request.urlopen = original
