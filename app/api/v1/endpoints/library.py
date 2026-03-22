from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session
from app.database.session import get_db
from app.crud import book as book_crud, member as member_crud, loan as loan_crud
from app.schemas import book as book_schema, member as member_schema, loan as loan_schema

router = APIRouter(prefix="/library", tags=["Library"])

# === BOOKS ===
@router.post("/books/", response_model=book_schema.BookResponse)
def add_book(book: book_schema.BookCreate, db: Session = Depends(get_db)):
    return book_crud.create_book(db, book)

@router.get("/books/")
def list_books(db: Session = Depends(get_db)):
    return book_crud.get_books(db)

# === MEMBERS ===
@router.post("/members/", response_model=member_schema.MemberResponse)
def add_member(member: member_schema.MemberCreate, db: Session = Depends(get_db)):
    return member_crud.create_member(db, member)

@router.get("/members/")
def list_members(db: Session = Depends(get_db)):
    return member_crud.get_members(db)

# === LOANS ===
@router.post("/borrow/", response_model=loan_schema.LoanResponse)
def borrow(book_loan: loan_schema.LoanCreate, db: Session = Depends(get_db)):
    return loan_crud.borrow_book(db, book_loan)

@router.get("/loans/")
def list_loans(db: Session = Depends(get_db)):
    return loan_crud.get_loans(db)

@router.put("/return/{loan_id}")
def return_book(loan_id: int, db: Session = Depends(get_db)):
    return loan_crud.return_book(db, loan_id)