from pydantic import BaseModel, Field, field_validator
import re

class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, description="Book title")
    author: str = Field(..., min_length=1, max_length=100, description="Author name")
    isbn: str = Field(..., min_length=10, max_length=17, description="ISBN-10 or ISBN-13")
    genre: str = Field(..., min_length=1, max_length=50)
    copies_available: int = Field(default=1, ge=0, description="Must be >= 0")

    @field_validator("isbn")
    @classmethod
    def validate_isbn(cls, v: str) -> str:
        # Very basic ISBN check (10 or 13 digits, allow - and spaces)
        cleaned = re.sub(r"[- ]", "", v)
        if not (len(cleaned) in (10, 13) and cleaned.isdigit()):
            raise ValueError("ISBN must be 10 or 13 digits (ISBN-10 or ISBN-13)")
        return v.strip()

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: int
    class Config:
        from_attributes = True