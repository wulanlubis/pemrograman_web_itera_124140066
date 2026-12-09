from typing import List, Optional
from ..models.author import Author
from ..models.book import Book


class AuthorService:
    @staticmethod
    def get_all(dbsession) -> List[Author]:
        return dbsession.query(Author).order_by(Author.id).all()

    @staticmethod
    def get_by_id(dbsession, author_id: int) -> Optional[Author]:
        return dbsession.get(Author, author_id)

    @staticmethod
    def get_by_email(dbsession, email: str) -> Optional[Author]:
        return dbsession.query(Author).filter(Author.email == email).first()

    @staticmethod
    def create(dbsession, data: dict) -> Author:
        author = Author(**data)
        dbsession.add(author)
        dbsession.flush()
        return author

    @staticmethod
    def update(dbsession, author: Author, data: dict) -> Author:
        for field, value in data.items():
            setattr(author, field, value)
        dbsession.add(author)
        dbsession.flush()
        return author

    @staticmethod
    def count_active_books(dbsession, author: Author) -> int:
        return (
            dbsession.query(Book)
            .filter(Book.author_id == author.id, Book.is_active == True)  # noqa: E712
            .count()
        )

    @staticmethod
    def delete(dbsession, author: Author) -> None:
        dbsession.delete(author)
        dbsession.flush()