def _create_author(testapp, email='tere@example.com'):
    res = testapp.post_json(
        '/api/v1/authors',
        {'name': 'Tere Liye', 'email': email},
        status=201,
    )
    return res.json['id']


def test_authors_create_and_list(testapp):
    author_id = _create_author(testapp)
    res = testapp.get('/api/v1/authors', status=200)
    assert len(res.json) == 1
    assert res.json[0]['id'] == author_id


def test_author_invalid_email(testapp):
    res = testapp.post_json(
        '/api/v1/authors',
        {'name': 'Tere Liye', 'email': 'bukan-email'},
        status=400,
    )
    assert 'email' in res.json['errors']


def test_book_create_with_relation(testapp):
    author_id = _create_author(testapp)
    res = testapp.post_json(
        '/api/v1/books',
        {'title': 'Bumi', 'isbn': '9786020000011', 'price': 89000, 'author_id': author_id},
        status=201,
    )
    assert res.json['author']['id'] == author_id


def test_book_unknown_author(testapp):
    res = testapp.post_json(
        '/api/v1/books',
        {'title': 'Bumi', 'isbn': '9786020000011', 'price': 89000, 'author_id': 999},
        status=400,
    )
    assert 'author_id' in res.json['errors']


def test_book_soft_delete(testapp):
    author_id = _create_author(testapp)
    book = testapp.post_json(
        '/api/v1/books',
        {'title': 'Bumi', 'isbn': '9786020000011', 'price': 89000, 'author_id': author_id},
        status=201,
    ).json
    testapp.delete('/api/v1/books/%d' % book['id'], status=204)
    testapp.get('/api/v1/books/%d' % book['id'], status=404)