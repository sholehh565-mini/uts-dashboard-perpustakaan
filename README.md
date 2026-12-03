
# Mini Dashboard Perpustakaan — UTS WAD

Nama: Sholehudin Hekmatiar  
NIM: 25120400005  
Soal: A (NIM ganjil) — Dashboard Perpustakaan

## Deskripsi
Aplikasi full-stack untuk melihat, mencari, mengurutkan, menambah, dan menghapus koleksi buku. Frontend menggunakan Vue 3 Composition API dan backend menggunakan FastAPI.

## Ambang batas status stok
- **Tersedia:** stok >= 6
- **Menipis:** stok 1 sampai 5
- **Stok Habis:** stok = 0

Ambang batas ini ditetapkan agar buku dengan stok lima atau kurang dapat dipantau dan segera diisi kembali.

## Struktur folder
- `backend/main.py`: REST API, validasi Pydantic, CORS, dan operasi data.
- `backend/books.json`: 20 data seed awal buatan untuk aplikasi.
- `frontend/src/App.vue`: antarmuka dan logika Vue.
- `frontend/src/style.css`: desain responsif.

## Persiapan
Pastikan Python 3.10+ dan Node.js versi LTS sudah terpasang.

## Menjalankan backend
Buka terminal pada folder proyek:
```bash
cd backend
python -m venv .venv
```
Aktifkan virtual environment:
- Windows PowerShell: `.venv\Scripts\Activate.ps1`
- Windows CMD: `.venv\Scripts\activate.bat`
- macOS/Linux: `source .venv/bin/activate`

Install dan jalankan:
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
Backend berjalan di `http://127.0.0.1:8000`. Dokumentasi API: `http://127.0.0.1:8000/docs`.

## Menjalankan frontend
Buka terminal kedua:
```bash
cd frontend
npm install
npm run dev
```
Buka alamat yang ditampilkan Vite, umumnya `http://localhost:5173`.

## Endpoint
- `GET /api/books` — mengambil semua buku.
- `POST /api/books` — menambahkan buku. Body JSON:
```json
{"judul":"Contoh Buku","penulis":"Nama Penulis","kategori":"Novel","stok":5}
```
- `DELETE /api/books/{id}` — menghapus buku berdasarkan ID.

## Implementasi ketentuan UTS
- Data backend disimpan dalam list Python dan dimuat dari `books.json`.
- Request/response divalidasi dengan Pydantic; stok wajib berupa bilangan bulat >= 0.
- Vue memakai `ref` untuk state dan `computed` untuk pencarian, pengurutan, dan empat statistik.
- Transformasi memakai `.filter()`, `.sort()`, `.map()`, `.reduce()`.
- Fetch memakai `async/await` dan `try/catch`.
- UI menampilkan status loading, error, kosong, dan data berhasil.
- CORS diaktifkan untuk alamat frontend lokal.
- CSS menggunakan media query untuk desktop, tablet, dan mobile.

## Catatan penyimpanan
Sesuai soal, data disimpan in-memory. Data yang ditambah atau dihapus akan kembali ke seed awal ketika backend dimulai ulang. Ini bukan database permanen.

## GitHub dan histori commit
Buat repository GitHub sendiri, lalu lakukan commit bertahap, misalnya:
1. `chore: setup project structure`
2. `feat: add FastAPI book endpoints and seed data`
3. `feat: build Vue dashboard layout`
4. `feat: add search sorting and statistics`
5. `feat: integrate create and delete API`
6. `style: make dashboard responsive`
7. `docs: add README and run instructions`

Jangan membuat commit palsu atau mengaku sudah mengunggah repository. Push repository setelah seluruh langkah diuji.
