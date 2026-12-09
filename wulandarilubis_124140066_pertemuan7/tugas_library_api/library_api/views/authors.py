from pyramid.view import view_config
from pyramid.httpexceptions import HTTPNotFound, HTTPBadRequest, HTTPNoContent

from ..services.author import AuthorService
from ..schemas.author import AuthorSchema, AuthorUpdateSchema
from ..schemas.book import BookSchema
from .utils import load_json


def _get_or_404(request):
    author = AuthorService.get_by_id(request.dbsession, int(request.matchdict['id']))
    if not author:
        raise HTTPNotFound()
    return author


@view_config(route_name='api_v1.authors', request_method='GET', renderer='json')
def list_authors(request):
    authors = AuthorService.get_all(request.dbsession)
    return AuthorSchema(many=True).dump(authors)


@view_config(route_name='api_v1.authors', request_method='POST', renderer='json')
def create_author(request):
    data = load_json(request, AuthorSchema())
    if AuthorService.get_by_email(request.dbsession, data['email']):
        raise HTTPBadRequest(
            json={'errors': {'email': ['Author with this email already exists']}}
        )
    author = AuthorService.create(request.dbsession, data)
    request.response.status = 201
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='GET', renderer='json')
def get_author(request):
    author = _get_or_404(request)
    result = AuthorSchema().dump(author)
    active_books = [b for b in author.books if b.is_active]
    result['books'] = BookSchema(many=True, exclude=('author',)).dump(active_books)
    return result


@view_config(route_name='api_v1.author', request_method='PUT', renderer='json')
def update_author(request):
    author = _get_or_404(request)
    data = load_json(request, AuthorUpdateSchema())
    if 'email' in data:
        other = AuthorService.get_by_email(request.dbsession, data['email'])
        if other and other.id != author.id:
            raise HTTPBadRequest(
                json={'errors': {'email': ['Author with this email already exists']}}
            )
    author = AuthorService.update(request.dbsession, author, data)
    return AuthorSchema().dump(author)


@view_config(route_name='api_v1.author', request_method='DELETE')
def delete_author(request):
    author = _get_or_404(request)
    if AuthorService.count_active_books(request.dbsession, author) > 0:
        raise HTTPBadRequest(
            json={'errors': {'author': ['Author still has active books']}}
        )
    AuthorService.delete(request.dbsession, author)
    return HTTPNoContent()