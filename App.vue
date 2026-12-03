
<script setup>
import { ref, computed, onMounted } from 'vue'

const API_URL = 'http://127.0.0.1:8000/api/books'
const books = ref([])
const search = ref('')
const sortOrder = ref('asc')
const loading = ref(false)
const saving = ref(false)
const errorMessage = ref('')
const successMessage = ref('')
const form = ref({ judul: '', penulis: '', kategori: '', stok: 0 })

const filteredBooks = computed(() => {
  const keyword = search.value.toLowerCase().trim()
  return books.value.filter(book =>
    book.judul.toLowerCase().includes(keyword) ||
    book.penulis.toLowerCase().includes(keyword)
  )
})

const displayedBooks = computed(() => {
  return [...filteredBooks.value].sort((a, b) => {
    const comparison = a.judul.localeCompare(b.judul, 'id')
    return sortOrder.value === 'asc' ? comparison : -comparison
  })
})

const totalBooks = computed(() => books.value.length)
const lowOrEmpty = computed(() => books.value.filter(book => book.stok <= 5).length)
const categoryCount = computed(() => new Set(books.value.map(book => book.kategori)).size)
const totalCopies = computed(() => books.value.reduce((sum, book) => sum + book.stok, 0))

function stockStatus(stock) {
  if (stock === 0) return 'Stok Habis'
  if (stock <= 5) return 'Menipis'
  return 'Tersedia'
}
function statusClass(stock) {
  if (stock === 0) return 'badge-empty'
  if (stock <= 5) return 'badge-low'
  return 'badge-good'
}

async function fetchBooks() {
  loading.value = true
  errorMessage.value = ''
  try {
    const response = await fetch(API_URL)
    if (!response.ok) throw new Error(`Server merespons ${response.status}`)
    books.value = await response.json()
  } catch (error) {
    errorMessage.value = 'Tidak dapat terhubung ke backend. Pastikan FastAPI sudah berjalan.'
  } finally {
    loading.value = false
  }
}

async function addBook() {
  if (!form.value.judul.trim() || !form.value.penulis.trim() || !form.value.kategori.trim()) {
    errorMessage.value = 'Semua kolom wajib diisi.'
    return
  }
  saving.value = true
  errorMessage.value = ''
  successMessage.value = ''
  try {
    const response = await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...form.value, stok: Number(form.value.stok) })
    })
    if (!response.ok) {
      const detail = await response.json()
      throw new Error(detail.detail?.[0]?.msg || 'Gagal menambahkan buku')
    }
    form.value = { judul: '', penulis: '', kategori: '', stok: 0 }
    successMessage.value = 'Buku berhasil ditambahkan.'
    await fetchBooks()
  } catch (error) {
    errorMessage.value = error.message || 'Terjadi kesalahan saat menambahkan buku.'
  } finally {
    saving.value = false
  }
}

async function deleteBook(id) {
  if (!confirm('Yakin ingin menghapus buku ini?')) return
  errorMessage.value = ''
  successMessage.value = ''
  try {
    const response = await fetch(`${API_URL}/${id}`, { method: 'DELETE' })
    if (!response.ok) throw new Error('Buku gagal dihapus.')
    successMessage.value = 'Buku berhasil dihapus.'
    await fetchBooks()
  } catch (error) {
    errorMessage.value = error.message
  }
}

onMounted(fetchBooks)
</script>

<template>
  <main class="page">
    <header class="topbar">
      <div class="brand"><div class="brand-mark">B</div><div><strong>Bookspace</strong><small>LIBRARY MANAGEMENT</small></div></div>
      <span class="top-label">Dashboard Perpustakaan</span>
    </header>

    <section class="intro">
      <div><p class="eyebrow">OVERVIEW PERPUSTAKAAN</p><h1>Dashboard Perpustakaan</h1><p class="subheading">Kelola koleksi buku dengan mudah dan terorganisir.</p></div>
      <div class="date-chip">● Sistem aktif</div>
    </section>

    <section class="stats">
      <article class="stat-card"><div class="stat-icon blue">▤</div><p>Total Buku</p><strong>{{ totalBooks }}</strong><small>Koleksi terdaftar</small></article>
      <article class="stat-card"><div class="stat-icon orange">!</div><p>Stok Menipis + Habis</p><strong>{{ lowOrEmpty }}</strong><small>Perlu diperhatikan</small></article>
      <article class="stat-card"><div class="stat-icon purple">▦</div><p>Jumlah Kategori</p><strong>{{ categoryCount }}</strong><small>Kategori berbeda</small></article>
      <article class="stat-card"><div class="stat-icon green">▣</div><p>Total Eksemplar</p><strong>{{ totalCopies }}</strong><small>Seluruh stok buku</small></article>
    </section>

    <section class="panel">
      <div class="panel-heading"><div><h2>Tambah Buku Baru</h2><p>Masukkan informasi buku ke dalam koleksi.</p></div></div>
      <form class="book-form" @submit.prevent="addBook">
        <label>Judul Buku<input v-model="form.judul" placeholder="Contoh: Negeri 5 Menara" required></label>
        <label>Penulis<input v-model="form.penulis" placeholder="Nama penulis" required></label>
        <label>Kategori<input v-model="form.kategori" placeholder="Contoh: Novel" required></label>
        <label>Stok<input v-model.number="form.stok" type="number" min="0" required></label>
        <button class="primary-btn" type="submit" :disabled="saving">{{ saving ? 'Menyimpan...' : '+ Tambah Buku' }}</button>
      </form>
      <p v-if="successMessage" class="notice success">{{ successMessage }}</p>
      <p v-if="errorMessage" class="notice error">{{ errorMessage }}</p>
    </section>

    <section class="panel list-panel">
      <div class="list-header"><div><h2>Daftar Koleksi Buku</h2><p>Data buku yang tersimpan di server.</p></div><span class="count">{{ displayedBooks.length }} buku</span></div>
      <div class="toolbar">
        <input class="search" v-model="search" placeholder="⌕  Cari judul atau penulis...">
        <select v-model="sortOrder" aria-label="Urutan judul"><option value="asc">Judul A–Z</option><option value="desc">Judul Z–A</option></select>
        <button class="refresh-btn" @click="fetchBooks">↻ Muat ulang</button>
      </div>
      <div v-if="loading" class="state">Memuat data buku...</div>
      <div v-else-if="displayedBooks.length === 0" class="state">Tidak ada buku yang cocok dengan pencarian.</div>
      <div v-else class="table-wrap">
        <table><thead><tr><th>NO.</th><th>JUDUL BUKU</th><th>PENULIS</th><th>KATEGORI</th><th>STOK</th><th>STATUS</th><th>AKSI</th></tr></thead>
          <tbody><tr v-for="(book, index) in displayedBooks" :key="book.id">
            <td class="muted">{{ index + 1 }}</td><td class="book-title">{{ book.judul }}</td><td>{{ book.penulis }}</td><td><span class="category">{{ book.kategori }}</span></td><td class="stock">{{ book.stok }}</td><td><span class="badge" :class="statusClass(book.stok)">{{ stockStatus(book.stok) }}</span></td><td><button class="delete-btn" @click="deleteBook(book.id)" :aria-label="`Hapus ${book.judul}`">Hapus</button></td>
          </tr></tbody>
        </table>
      </div>
    </section>
    <footer>Bookspace · Mini Dashboard Full-Stack · Vue 3 + FastAPI</footer>
  </main>
</template>
