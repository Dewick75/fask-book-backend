from pydantic import BaseModel, Field, EmailStr
from datetime import date

class MemberBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr = Field(..., description="Valid email address")
    phone: str = Field(..., min_length=8, max_length=20, description="Phone number")

class MemberCreate(MemberBase):
    pass

class MemberResponse(MemberBase):
    id: int
    joined_date: date
    class Config:
        from_attributes = True