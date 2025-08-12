from pydantic import BaseModel, validator
from typing import List


class Children(BaseModel):
    name: str
    lasrname: str
    age: int


class Person(BaseModel):
    name: str
    age: int
    children: List[Children]

    @validator('name')
    def validateName(cls, raw_name):
        min_len: 2
        max_len: 15
        if max_len>len(raw_name)>min_len:
            return raw_name
        else:
            raise ValueError(f"name must be in range: [{min_len} - {max_len}], but actual -> '{raw_name}', len = {len(raw_name)} ")



    @validator('age')

    def validateAge(cls, raw_age):
        min_len: 2
        max_len: 130
        if max_len>len(raw_age)>min_len:
            return raw_age
        else:
            raise ValueError(f"age must be in range: [{min_len} - {max_len}], but actual -> '{raw_age}'")