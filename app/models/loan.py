from sqlmodel import SQLModel, Field, Relationship
from datetime import date
from typing import Optional

class Loan(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    book_id: int = Field(foreign_key="book.id")
    member_id: int = Field(foreign_key="member.id")
    borrow_date: date = Field(default_factory=date.today)
    due_date: date
    return_date: Optional[date] = None