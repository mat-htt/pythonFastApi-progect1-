from pydantic import BaseModel
from sqlalchemy import Column, Integer, String
from database import Base


class CarDto(BaseModel):
    brand: str
    mark: str
    year: int


























