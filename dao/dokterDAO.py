from mysql.connector import Error
from model.pasien_model import ModelPasien
from model.kunjungan import ModelKunjungan
from config.database import Database


class DokterDao:
    def __init__(self):
        self.db = Database()

    def simpan_pemeriksaan(
        self,
        pasien: ModelPasien,
        kunjungan: ModelKunjungan,
        daftar_obat: list[dict]
    ) -> dict:
        koneksi = None
        cursor = None

        try:
            koneksi = self.db._getConnection()
            cursor = koneksi.cursor(dictionary=True, buffered=True)
            koneksi.start_transaction()

            # 1. Cek apakah pasien sudah ada
            query_cek = "SELECT id_pasien, no_rm FROM pasien WHERE id_pasien = %s OR no_rm = %s LIMIT 1"
            cursor.execute(query_cek, (pasien.id_pasien, pasien.no_rm))
            pasien_ada = cursor.fetchone()

            if pasien_ada:
                id_pasien = pasien_ada["id_pasien"]
                no_rm_final = pasien_ada["no_rm"]
            else:
                cursor.execute("SELECT COALESCE(MAX(id_pasien), 0) + 1 AS next_id FROM pasien")
                next_id = int(cursor.fetchone()["next_id"])
                no_rm_final = f"RM-{next_id:04d}"

                query_add = """
                    INSERT INTO pasien (no_rm, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, no_hp)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(query_add, (
                    no_rm_final,
                    pasien.nama,
                    pasien.tanggal_lahir,
                    pasien.jenis_kelamin,
                    pasien.alamat,
                    pasien.no_telepon
                ))
                id_pasien = cursor.lastrowid

            # 2. Input ke tabel kunjungan memakai objek ModelKunjungan
            query_kunjungan = """
                INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, diagnosis, keluhan)
                VALUES (%s, %s, NOW(), %s, %s)
            """
            cursor.execute(query_kunjungan, (
                id_pasien,
                kunjungan.id_dokter,
                kunjungan.diagnosis,
                kunjungan.keluhan
            ))
            id_kunjungan = cursor.lastrowid

            # 3. Input resep & detail_resep jika ada obat
            id_resep = None
            if daftar_obat:
                query_resep = "INSERT INTO resep (id_kunjungan, tanggal_resep) VALUES (%s, NOW())"
                cursor.execute(query_resep, (id_kunjungan,))
                id_resep = cursor.lastrowid

                query_detail = """
                    INSERT INTO detail_resep (id_resep, id_obat)
                    VALUES (%s, %s)
                """
                for item in daftar_obat:
                    cursor.execute(query_detail, (
                        id_resep,
                        item["id_obat"]
                    ))

            koneksi.commit()
            return {
                "id_pasien": id_pasien,
                "no_rm": no_rm_final,
                "id_kunjungan": id_kunjungan,
                "id_resep": id_resep
            }

        except Error as e:
            if koneksi and koneksi.is_connected():
                koneksi.rollback()
            raise Exception(f"Gagal memproses data pasien: {e}")

        finally:
            if cursor:
                cursor.close()
            if koneksi and koneksi.is_connected():
                koneksi.close()

    def cari_pasien(self, keyword: str) -> list[dict]:
        koneksi = None
        cursor = None
        try:
            koneksi = self.db._getConnection()
            cursor = koneksi.cursor(dictionary=True, buffered=True)
            query = """
                SELECT 
                    p.id_pasien,
                    p.no_rm,
                    p.nama_pasien,
                    p.jenis_kelamin,
                    p.tanggal_lahir,
                    p.no_hp,
                    p.alamat,
                    (SELECT k.diagnosis FROM kunjungan k WHERE k.id_pasien = p.id_pasien ORDER BY k.tanggal_kunjungan DESC LIMIT 1) AS diagnosis,
                    (SELECT k.keluhan FROM kunjungan k WHERE k.id_pasien = p.id_pasien ORDER BY k.tanggal_kunjungan DESC LIMIT 1) AS keluhan
                FROM pasien p
                WHERE p.nama_pasien LIKE %s OR p.no_rm LIKE %s
                ORDER BY p.id_pasien DESC
            """
            param = f"%{keyword}%"
            cursor.execute(query, (param, param))
            return cursor.fetchall()
        except Error as e:
            raise Exception(f"Gagal mencari data pasien: {e}")
        finally:
            if cursor:
                cursor.close()
            if koneksi and koneksi.is_connected():
                koneksi.close()