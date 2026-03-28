from pydantic import BaseModel, Field, field_validator
from typing import Annotated, Optional
from datetime import datetime

class BookBase(BaseModel):
    isbn: str
    title: Annotated[str, Field(max_length=50, title='Name of the book')]
    author: Annotated[str, Field(max_length=20, title='Name of the author')]
    year: int
    genre: Optional[str] = None
    description: Optional[str] = None
    quantity: int = 1

    @field_validator('year')
    @classmethod
    def validate_year(cls, value: int):
        current_year = datetime.now().year
        if value > current_year:
            raise ValueError(f'Year cannot be in the future, max: {current_year}')
        return value

class BookCreate(BookBase):
    pass

class Book(BookBase):
    class Config:
        from_attributes = True

class BookEntryBase(BaseModel):
    isbn: str

class BookEntry(BookEntryBase):
    id: int
    timestamp: datetime
    title: Optional[str] = None

    class Config:
        from_attributes = True