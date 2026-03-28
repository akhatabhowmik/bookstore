from backend.model import Book, BookEntry
from sqlalchemy.orm import Session
from backend.schemas import BookCreate
from datetime import datetime
from typing import Optional

def create_book(db: Session, data: BookCreate):
    # 1. Check if the book summary already exists in 'books' table
    existing_book = db.query(Book).filter(Book.isbn == data.isbn).first()
    
    if existing_book:
        # Increment quantity
        existing_book.quantity += data.quantity
        db.commit()
        db.refresh(existing_book)
        book_instance = existing_book
    else:
        # Create new book summary
        book_instance = Book(**data.model_dump())
        db.add(book_instance)
        db.commit()
        db.refresh(book_instance)

    # 2. Always create an audit log entry in 'book_entries'
    new_entry = BookEntry(isbn=data.isbn, timestamp=datetime.now())
    db.add(new_entry)
    db.commit()
    
    return book_instance

def get_books(db: Session):
    return db.query(Book).all()

def fetch_book(db: Session, isbn: str):
    return db.query(Book).filter(Book.isbn == isbn).first()

def update_book(db: Session, isbn: str, data: BookCreate):
    db_book = fetch_book(db, isbn)
    if db_book:
        for key, value in data.model_dump().items():
            setattr(db_book, key, value)
        db.commit()
        db.refresh(db_book)
        return db_book
    return None

def delete_book(db: Session, isbn: str):
    db_book = fetch_book(db, isbn)
    if db_book:
        db.delete(db_book)
        db.commit()
        return True
    return False

def get_book_entries(db: Session, isbn: Optional[str] = None):
    query = db.query(BookEntry)
    if isbn:
        query = query.filter(BookEntry.isbn == isbn)
    entries = query.all()
    for entry in entries:
        # Dynamically fetch the title from the related book record
        entry.title = entry.book.title
    return entries