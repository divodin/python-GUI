from mysql.connector import Error


class DatabaseSchema:

    def __init__(self, db):
        self.db = db

    def initialize(self):

        koneksi = None
        cursor = None

        daftar_tabel = [

            # 1. TABEL PASIEN
            """
            CREATE TABLE IF NOT EXISTS pasien (
                id_pasien BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                no_rm VARCHAR(20) NOT NULL UNIQUE,
                nama_pasien VARCHAR(100) NOT NULL,
                tanggal_lahir DATE,
                jenis_kelamin ENUM('L', 'P'),
                alamat VARCHAR(255),
                no_hp VARCHAR(20),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                INDEX idx_pasien_nama (nama_pasien),
                INDEX idx_pasien_no_hp (no_hp)
            ) ENGINE=InnoDB
            """,

            # 2. TABEL DOKTER
            """
            CREATE TABLE IF NOT EXISTS dokter (
                id_dokter INT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                nama_dokter VARCHAR(100) NOT NULL,
                username VARCHAR(50) NOT NULL UNIQUE,
                password VARCHAR(255) NOT NULL
            ) ENGINE=InnoDB
            """,

            # 3. TABEL OBAT
            """
            CREATE TABLE IF NOT EXISTS obat (
                id_obat BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                kode_obat VARCHAR(30) NOT NULL UNIQUE,
                nama_obat VARCHAR(100) NOT NULL,
                satuan VARCHAR(30) NOT NULL,
                dosis VARCHAR(50),
                status_aktif TINYINT(1) DEFAULT 1,

                INDEX idx_obat_nama (nama_obat)
            ) ENGINE=InnoDB
            """,

            # 4. TABEL KUNJUNGAN
            """
            CREATE TABLE IF NOT EXISTS kunjungan (
                id_kunjungan BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                id_pasien BIGINT UNSIGNED NOT NULL,
                id_dokter INT UNSIGNED NOT NULL,

                tanggal_kunjungan DATETIME
                    DEFAULT CURRENT_TIMESTAMP,

                keluhan TEXT NOT NULL,
                diagnosis TEXT,
                tindakan TEXT,

                FOREIGN KEY (id_pasien)
                    REFERENCES pasien(id_pasien)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT,

                FOREIGN KEY (id_dokter)
                    REFERENCES dokter(id_dokter)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT,

                INDEX idx_kunjungan_pasien_tanggal
                    (id_pasien, tanggal_kunjungan),

                INDEX idx_kunjungan_dokter_tanggal
                    (id_dokter, tanggal_kunjungan),

                INDEX idx_kunjungan_tanggal
                    (tanggal_kunjungan)
            ) ENGINE=InnoDB
            """,

            # 5. TABEL RESEP
            """
            CREATE TABLE IF NOT EXISTS resep (
                id_resep BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                id_kunjungan BIGINT UNSIGNED NOT NULL,

                tanggal_resep DATETIME
                    DEFAULT CURRENT_TIMESTAMP,

                catatan VARCHAR(255),

                UNIQUE (id_kunjungan),

                FOREIGN KEY (id_kunjungan)
                    REFERENCES kunjungan(id_kunjungan)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT
            ) ENGINE=InnoDB
            """,

            # 6. TABEL DETAIL RESEP
            """
            CREATE TABLE IF NOT EXISTS detail_resep (
                id_detail_resep BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
                id_resep BIGINT UNSIGNED NOT NULL,
                id_obat BIGINT UNSIGNED NOT NULL,

                dosis VARCHAR(100) NOT NULL,
                frekuensi VARCHAR(100) DEFAULT '-',
                durasi_hari SMALLINT UNSIGNED,
                jumlah DECIMAL(10,2) NOT NULL,
                aturan_pakai VARCHAR(255),

                UNIQUE (id_resep, id_obat),

                CHECK (jumlah > 0),

                FOREIGN KEY (id_resep)
                    REFERENCES resep(id_resep)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT,

                FOREIGN KEY (id_obat)
                    REFERENCES obat(id_obat)
                    ON UPDATE CASCADE
                    ON DELETE RESTRICT,

                INDEX idx_detail_obat (id_obat)
            ) ENGINE=InnoDB
            """
        ]

        try:
            koneksi = self.db._getConnection()
            cursor = koneksi.cursor()

            for query in daftar_tabel:
                cursor.execute(query)

            self._isi_data_awal(cursor)

            koneksi.commit()

            print("Schema database berhasil diperiksa.")
            print("Seluruh tabel klinik siap digunakan.")

        except Error as e:
            print(f"Error saat membuat schema: {e}")
            raise

        finally:
            if cursor:
                cursor.close()

            if koneksi and koneksi.is_connected():
                koneksi.close()

    def _isi_data_awal(self, cursor):
        """Isi data minimal agar aplikasi bisa langsung dipakai pada database baru."""

        # Akun dokter default (hanya dibuat jika tabel dokter masih kosong)
        cursor.execute("SELECT COUNT(*) AS jumlah FROM dokter")
        if cursor.fetchone()[0] == 0:
            cursor.execute(
                """
                INSERT INTO dokter (nama_dokter, username, password)
                VALUES (%s, %s, %s)
                """,
                ("dr. Admin", "admin", "admin123")
            )
            print("Akun dokter default dibuat -> username: admin | password: admin123")

        # Contoh data obat (hanya dibuat jika tabel obat masih kosong)
        cursor.execute("SELECT COUNT(*) AS jumlah FROM obat")
        if cursor.fetchone()[0] == 0:
            contoh_obat = [
                ("OBT-001", "Paracetamol", "Tablet", "500 mg"),
                ("OBT-002", "Amoxicillin", "Kapsul", "500 mg"),
                ("OBT-003", "Ibuprofen", "Tablet", "400 mg"),
                ("OBT-004", "Cetirizine", "Tablet", "10 mg"),
                ("OBT-005", "Oralit", "Sachet", "200 ml"),
                ("OBT-006", "Ambroxol", "Sirup", "15 mg/5 ml"),
            ]
            cursor.executemany(
                """
                INSERT INTO obat (kode_obat, nama_obat, satuan, dosis)
                VALUES (%s, %s, %s, %s)
                """,
                contoh_obat
            )
            print("Contoh data obat berhasil ditambahkan.")