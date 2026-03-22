from datetime import date
from sqlmodel import Session, select
from app.models.loan import Loan
from app.models.book import Book
from app.schemas.loan import LoanCreate
from fastapi import HTTPException

def borrow_book(db: Session, loan: LoanCreate) -> Loan:
    # Check book availability
    book = db.get(Book, loan.book_id)
    if not book or book.copies_available <= 0:
        raise HTTPException(status_code=400, detail="Book not available")
    
    # Create loan
    db_loan = Loan(**loan.model_dump())
    db.add(db_loan)
    # Decrease copies
    book.copies_available -= 1
    db.add(book)
    db.commit()
    db.refresh(db_loan)
    return db_loan

def get_loans(db: Session):
    return db.exec(select(Loan)).all()

def return_book(db: Session, loan_id: int) -> Loan:
    loan = db.get(Loan, loan_id)
    if not loan or loan.return_date:
        raise HTTPException(status_code=400, detail="Invalid loan")
    
    loan.return_date = date.today()
    # Increase copies back
    book = db.get(Book, loan.book_id)
    book.copies_available += 1
    db.add(loan)
    db.add(book)
    db.commit()
    db.refresh(loan)
    return loan