from sqlalchemy import Column, String, Float, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Book(BaseModel):
    """Model buku."""
    __tablename__ = 'books'

    title = Column(String(150), nullable=False, index=True)
    isbn = Column(String(20), unique=True, nullable=False)
    price = Column(Float, nullable=False)
    year = Column(Integer, nullable=True)
    is_active = Column(Boolean, default=True)
    author_id = Column(Integer, ForeignKey('authors.id'), nullable=False)

    author = relationship('Author', back_populates='books')

    def __repr__(self):
        return f"<Book(title='{self.title}', isbn='{self.isbn}')>"