
from pathlib import Path
import json
from typing import List

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
SEED_FILE = BASE_DIR / "books.json"

class BookCreate(BaseModel):
    judul: str = Field(min_length=1, max_length=150)
    penulis: str = Field(min_length=1, max_length=100)
    kategori: str = Field(min_length=1, max_length=60)
    stok: int = Field(ge=0)

class Book(BookCreate):
    id: int

def load_seed() -> List[dict]:
    with SEED_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)

books = load_seed()

app = FastAPI(
    title="API Dashboard Perpustakaan",
    description="REST API untuk mengelola data buku perpustakaan.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "API Dashboard Perpustakaan aktif"}

@app.get("/api/books", response_model=List[Book], summary="Mengambil semua buku")
def get_books():
    return books

@app.post("/api/books", response_model=Book, status_code=201, summary="Menambahkan buku")
def create_book(payload: BookCreate):
    new_id = max((book["id"] for book in books), default=0) + 1
    new_book = {"id": new_id, **payload.model_dump()}
    books.append(new_book)
    return new_book

@app.delete("/api/books/{book_id}", summary="Menghapus buku berdasarkan ID")
def delete_book(book_id: int):
    for index, book in enumerate(books):
        if book["id"] == book_id:
            deleted = books.pop(index)
            return {"message": "Buku berhasil dihapus", "data": deleted}
    raise HTTPException(status_code=404, detail="Buku tidak ditemukan")
