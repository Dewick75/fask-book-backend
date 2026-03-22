from sqlmodel import Session, select
from app.models.member import Member
from app.schemas.member import MemberCreate
from fastapi import HTTPException, status

def create_member(db: Session, member: MemberCreate) -> Member:
    existing = db.exec(select(Member).where(Member.email == member.email)).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Member with email '{member.email}' already exists"
        )
    db_member = Member(**member.model_dump())
    db.add(db_member)
    db.commit()
    db.refresh(db_member)
    return db_member

def get_members(db: Session):
    return db.exec(select(Member)).all()