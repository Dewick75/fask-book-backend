from sqlmodel import SQLModel, Field
from typing import Optional

class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    author: str
    isbn: str = Field(unique=True, index=True)
    genre: str
    copies_available: int = Field(default=1, ge=0)