from backend.db import Base
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

class Book(Base):
    __tablename__ = "books"
    
    isbn = Column(String, primary_key=True, index=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    year = Column(Integer)
    genre = Column(String)
    description = Column(String)
    quantity = Column(Integer, default=0)

    # Relationship to the entry log
    entries = relationship("BookEntry", back_populates="book", cascade="all, delete-orphan")

class BookEntry(Base):
    __tablename__ = "book_entries"

    id = Column(Integer, primary_key=True, index=True)
    isbn = Column(String, ForeignKey("books.isbn"), nullable=False)
    timestamp = Column(DateTime, default=datetime.now)

    # Relationship back to the book
    book = relationship("Book", back_populates="entries")
