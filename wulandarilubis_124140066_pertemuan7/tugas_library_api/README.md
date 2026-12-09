# Library API (Pertemuan 7)

## Identitas
- Nama  : Wulandari Lubis
- NIM   : 124140066
- Kelas : RA

## Deskripsi
REST API pengelolaan perpustakaan menggunakan Pyramid, SQLAlchemy ORM,
Alembic, PostgreSQL, dan Marshmallow, dengan arsitektur berlapis
(views, schemas, services, models).

## Relasi Model
**Author (1) --- (N) Book**

| Model  | Tabel   | Kolom penting |
|--------|---------|---------------|
| Author | authors | id, name, email (unik), bio |
| Book   | books   | id, title, isbn (unik), price, year, is_active, author_id (FK ke authors.id) |

- Satu penulis dapat memiliki banyak buku (`Author.books`).
- Setiap buku dimiliki tepat satu penulis (`Book.author`).
- Aturan bisnis: buku dihapus secara soft delete (`is_active = False`);
  penulis tidak dapat dihapus selama masih memiliki buku aktif;
  `author_id` dan ISBN divalidasi di service/view.

## Instalasi
```cmd
python -m venv venv
venv\Scripts\activate
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"
```

## Konfigurasi .env
Salin `.env.example` menjadi `.env` lalu isi password PostgreSQL Anda.
Buat database:
```cmd
psql -U postgres -h localhost -c "CREATE DATABASE library_api_db;"
```

## Migrasi Alembic
```cmd
alembic -c development.ini revision --autogenerate -m "Create author and book"
alembic -c development.ini upgrade head
```

## Seeding data awal
```cmd
python -m library_api.scripts.initialize_db
```

## Menjalankan server
```cmd
pserve development.ini
```
Server berjalan di http://localhost:6543

## Menjalankan test
```cmd
pytest tests/test_api.py
```

## Endpoint
| Method | Endpoint | Fungsi | Status |
|--------|----------|--------|--------|
| GET | /api/v1/authors | Daftar penulis | 200 |
| POST | /api/v1/authors | Buat penulis | 201 |
| GET | /api/v1/authors/{id} | Detail penulis + daftar buku | 200 |
| PUT | /api/v1/authors/{id} | Ubah penulis | 200 |
| DELETE | /api/v1/authors/{id} | Hapus penulis (ditolak jika masih punya buku aktif) | 204 / 400 |
| GET | /api/v1/books | Daftar buku aktif (opsional `?author_id=`) | 200 |
| POST | /api/v1/books | Buat buku | 201 |
| GET | /api/v1/books/{id} | Detail buku | 200 |
| PUT | /api/v1/books/{id} | Ubah buku | 200 |
| DELETE | /api/v1/books/{id} | Soft delete buku | 204 |

## Frontend React
Bagian bonus tidak dikerjakan.