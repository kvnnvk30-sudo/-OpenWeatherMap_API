import os
import pytest
import requests


api_key = os.getenv("WEATHER_API_KEY", "your key")


@pytest.fixture
def client():
    session = requests.Session()
    session.base_url = "https://api.openweathermap.org/data/2.5"
    def _get_data(country:str):
        url = f"{session.base_url}/weather?q={country}&appid={api_key}&units=metric"
        print(f"\n---> МОЙ URL ДЛЯ ЗАПРОСА: {url} <---")
        return session.get(url).json()
    return _get_data


@pytest.fixture
def weather_response(request,client):
    country,model_class=request.param
    return model_class(**client(country))



