from enum import Enum
from pydantic import BaseModel


class GenreURLChoices(Enum):
    ROCK = 'rock'
    POP = 'pop'
    POP_ROCK = 'pop rock'
    GRUNGE = 'grunge'


class Album(BaseModel):
    name: str
    release_date: str


class Band(BaseModel):
    id:int
    name:str
    genre:str
    albums:list[Album] = []
