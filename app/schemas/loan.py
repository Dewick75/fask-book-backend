from pydantic import BaseModel
from datetime import date
from typing import Optional

class LoanBase(BaseModel):
    book_id: int
    member_id: int
    due_date: date

class LoanCreate(LoanBase):
    pass

class LoanResponse(LoanBase):
    id: int
    borrow_date: date
    return_date: Optional[date]
    class Config:
        from_attributes = True