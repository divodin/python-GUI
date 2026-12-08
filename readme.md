# 🏥 KLINIK SEHAT — Sistem Antrean & Rekam Medis Klinik

Aplikasi desktop berbasis **Python (Tkinter)** dan **MySQL** untuk mengelola antrean pasien secara *real-time*, pencatatan pemeriksaan dokter, riwayat rekam medis elektronik, hingga pembuatan resep digital dalam bentuk **QR Code**.

---

## ✨ Fitur Aplikasi

* **Dashboard Antrean Pasien (Real-Time):**
  * Pengambilan nomor antrean otomatis (`A-001`, `A-002`, dst.).
  * Tampilan layar antrean yang sinkron secara langsung dengan ruang pemeriksaan dokter tanpa perlu *reload* manual.
* **Autentikasi Dokter:**
  * Login terpisah bagi dokter untuk mengakses form pemeriksaan dan database pasien.
* **Pemeriksaan & Rekam Medis Elektronik:**
  * Pembuatan **Nomor Rekam Medis (`no_rm`)** otomatis untuk pasien baru.
  * Fitur **Cari Pasien** berdasarkan nama atau No. RM dengan pengisian otomatis biodata pasien lama ke form pemeriksaan.
  * Penyimpanan data pasien, kunjungan, dan resep dalam satu transaksi database MySQL.
* **Resep Obat & QR Code:**
  * Pencarian obat dari database, pengaturan jumlah/satuan, dan penambahan ke tabel resep.
  * Penguncian pemanggilan pasien berikutnya sebelum dokter mencetak resep pasien yang baru selesai diperiksa.
  * Pembuatan **QR Code Resep Elektronik** beserta daftar obat siap pindai.

---

## 🛠️ Teknologi & Library

* **Bahasa:** Python 3.10+
* **GUI:** Tkinter & `ttk`
* **Database:** MySQL 8.0+
* **Dependensi Python:**
  * `mysql-connector-python`
  * `qrcode`
  * `Pillow`

---

## 📁 Struktur Proyek

```text
klinik_sehat/
├── config/
│   ├── database.py         # Konfigurasi koneksi database MySQL
│   └── schema.py           # Script pembuatan tabel database otomatis
├── dao/
│   ├── dokterDAO.py        # Query & transaksi pasien, kunjungan, resep
│   ├── loginDAO.py         # Autentikasi akun dokter
│   └── obatDAO.py          # Pencarian dan daftar obat
├── gui/
│   ├── dashboard_utama.py  # Layar antrean utama pasien
│   ├── login.py            # Jendela login dokter
│   └── dokter_menu.py      # Dashboard pemeriksaan dokter & popup QR resep
├── model/
│   ├── pasien_model.py     # Model data pasien
│   └── kunjungan.py        # Model data kunjungan
├── main.py                 # File utama untuk menjalankan aplikasi
├── requirements.txt        # Daftar library Python yang dibutuhkan
└── README.md
```

---

## 🚀 Cara Menjalankan

1. Install dependensi:

   ```bash
   pip install -r requirements.txt
   ```

2. Sesuaikan koneksi MySQL di `config/database.py` (`DB_HOST`, `DB_USER`, `DB_PASSWORD`).

3. Jalankan aplikasi:

   ```bash
   python main.py
   ```

4. Database, tabel, dan data awal dibuat otomatis saat aplikasi pertama kali dijalankan.

**Akun dokter default** (dibuat otomatis jika tabel `dokter` masih kosong):

| Username | Password   |
| -------- | ---------- |
| `admin`  | `admin123` |
