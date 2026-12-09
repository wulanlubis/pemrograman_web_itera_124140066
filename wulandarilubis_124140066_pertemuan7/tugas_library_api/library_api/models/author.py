from sqlalchemy import Column, String, Text
from sqlalchemy.orm import relationship
from .base import BaseModel


class Author(BaseModel):
    """Model penulis."""
    __tablename__ = 'authors'

    name = Column(String(100), nullable=False, index=True)
    email = Column(String(120), unique=True, nullable=False)
    bio = Column(Text, nullable=True)

    books = relationship('Book', back_populates='author')

    def __repr__(self):
        return f"<Author(name='{self.name}')>"