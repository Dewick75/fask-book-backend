from sqlmodel import SQLModel, Field
from datetime import date
from typing import Optional

class Member(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str = Field(unique=True, index=True)
    phone: str
    joined_date: date = Field(default_factory=date.today)