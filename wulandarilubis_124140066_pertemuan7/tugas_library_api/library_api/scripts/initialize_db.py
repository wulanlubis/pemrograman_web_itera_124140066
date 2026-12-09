import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.author import Author
from ..models.book import Book


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    with transaction.manager:
        db = get_tm_session(session_factory, transaction.manager)

        author = db.query(Author).filter_by(email='tere@example.com').first()
        if not author:
            author = Author(name='Tere Liye', email='tere@example.com',
                            bio='Penulis novel Indonesia')
            db.add(author)
            db.flush()

        if not db.query(Book).filter_by(isbn='9786020000011').first():
            db.add(Book(title='Bumi', isbn='9786020000011', price=89000,
                        year=2014, author_id=author.id))


if __name__ == '__main__':
    main()