from sqlmodel import Session, select
from fastapi import HTTPException, status
from app.models.book import Book
from app.schemas.book import BookCreate

def create_book(db: Session, book: BookCreate) -> Book:
    # Check if ISBN already exists
    existing = db.exec(select(Book).where(Book.isbn == book.isbn)).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Book with ISBN '{book.isbn}' already exists"
        )

    db_book = Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def get_books(db: Session):
    return db.exec(select(Book)).all()