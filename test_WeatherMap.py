import pytest
from models import WeatherResponse


@pytest.mark.parametrize(
    "weather_response",
    [("Kyiv",WeatherResponse)],
    indirect=True
)
def test_validate_weather(weather_response):
    assert weather_response.name == "Kyiv"
    assert isinstance(weather_response.main.temp, (float, int))

@pytest.mark.parametrize(
    "weather_response",
    [("London",WeatherResponse)],
    indirect=True
)
def test_validate_wind(weather_response):
    assert weather_response.name == "London"
    assert weather_response.wind.speed >= 0


@pytest.mark.parametrize(
    "weather_response",
    [("Berlin",WeatherResponse)],
    indirect=True
)
def test_validate_humidity(weather_response):
    assert weather_response.name == "Berlin"
    assert 0 <= weather_response.main.humidity <= 100