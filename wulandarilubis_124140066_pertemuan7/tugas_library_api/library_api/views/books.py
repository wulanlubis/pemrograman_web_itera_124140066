from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent

from ..services.author import AuthorService
from ..services.book import BookService
from ..schemas.book import BookSchema, BookUpdateSchema
from .utils import load_json


def _get_or_404(request):
    book = BookService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not book or not book.is_active:
        raise HTTPNotFound()
    return book


def _ensure_author_exists(request, author_id):
    if not AuthorService.get_by_id(request.dbsession, author_id):
        raise HTTPBadRequest(json={'errors': {'author_id': ['Author not found']}})


@view_config(route_name='api_v1.books', request_method='GET', renderer='json')
def list_books(request):
    author_id = request.params.get('author_id')
    author_id = int(author_id) if author_id and author_id.isdigit() else None
    books = BookService.get_all(request.dbsession, author_id)
    return BookSchema(many=True).dump(books)


@view_config(route_name='api_v1.books', request_method='POST', renderer='json')
def create_book(request):
    data = load_json(request, BookSchema())
    _ensure_author_exists(request, data['author_id'])
    if BookService.get_by_isbn(request.dbsession, data['isbn']):
        raise HTTPBadRequest(
            json={'errors': {'isbn': ['Book with this ISBN already exists']}}
        )
    book = BookService.create(request.dbsession, data)
    request.response.status = 201
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='GET', renderer='json')
def get_book(request):
    return BookSchema().dump(_get_or_404(request))


@view_config(route_name='api_v1.book', request_method='PUT', renderer='json')
def update_book(request):
    book = _get_or_404(request)
    data = load_json(request, BookUpdateSchema())
    if 'author_id' in data:
        _ensure_author_exists(request, data['author_id'])
    book = BookService.update(request.dbsession, book, data)
    return BookSchema().dump(book)


@view_config(route_name='api_v1.book', request_method='DELETE')
def delete_book(request):
    book = _get_or_404(request)
    BookService.delete(request.dbsession, book)
    return HTTPNoContent()