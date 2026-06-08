from pydantic import BaseModel
from typing import List, Union


class MainInfo(BaseModel):
    temp: Union[float,int]
    humidity: int


class WindInfo(BaseModel):
    speed: Union[float,int]


class WeatherCondition(BaseModel):
    main: str
    description: str


class WeatherResponse(BaseModel):
    name: str
    main: MainInfo
    wind: WindInfo
    weather: List[WeatherCondition]