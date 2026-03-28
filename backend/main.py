from fastapi import FastAPI, Depends, HTTPException
from backend import services, model, schemas
from backend.db import get_db, engine
from sqlalchemy.orm import Session
from typing import List, Optional

app = FastAPI()

@app.get("/books", response_model=List[schemas.Book])
def get_all_books(db: Session = Depends(get_db)):
    return services.get_books(db)

@app.get("/books/{isbn}", response_model=schemas.Book)
def fetch_book_by_isbn(isbn: str, db: Session = Depends(get_db)):
    book_queryset = services.fetch_book(db, isbn)
    if book_queryset:
        return book_queryset
    raise HTTPException(status_code=404, detail="Book not found") 

@app.post("/books", response_model=schemas.Book)
def create_new_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    return services.create_book(db, book)

@app.put("/books/{isbn}", response_model=schemas.Book)
def update_book_by_isbn(isbn: str, book: schemas.BookCreate, db: Session = Depends(get_db)):
    db_update = services.update_book(db, isbn, book)
    if not db_update:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_update

@app.delete("/books/{isbn}")
def delete_book_by_isbn(isbn: str, db: Session = Depends(get_db)):
    db_delete = services.delete_book(db, isbn)
    if not db_delete:
        raise HTTPException(status_code=404, detail="Book not found")
    return {"message": "Book deleted successfully"}

@app.get("/books/{isbn}/entries", response_model=List[schemas.BookEntry])
def get_book_entries(isbn: str, db: Session = Depends(get_db)):
    return services.get_book_entries(db, isbn)