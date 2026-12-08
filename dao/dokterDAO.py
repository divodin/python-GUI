from uuid import uuid4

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
            pasien_ada = None
            if pasien.id_pasien or pasien.no_rm:
                query_cek = (
                    "SELECT id_pasien, no_rm FROM pasien "
                    "WHERE id_pasien = %s OR no_rm = %s LIMIT 1"
                )
                cursor.execute(query_cek, (pasien.id_pasien, pasien.no_rm))
                pasien_ada = cursor.fetchone()

            if pasien_ada:
                id_pasien = pasien_ada["id_pasien"]
                no_rm_final = pasien_ada["no_rm"]
            else:
                # no_rm sementara agar kolom NOT NULL UNIQUE tetap terpenuhi,
                # lalu diganti nomor rekam medis asli setelah id_pasien didapat.
                no_rm_sementara = f"TMP-{uuid4().hex[:12]}"

                query_add = """
                    INSERT INTO pasien (no_rm, nama_pasien, tanggal_lahir, jenis_kelamin, alamat, no_hp)
                    VALUES (%s, %s, %s, %s, %s, %s)
                """
                cursor.execute(query_add, (
                    no_rm_sementara,
                    pasien.nama,
                    pasien.tanggal_lahir,
                    pasien.jenis_kelamin,
                    pasien.alamat,
                    pasien.no_telepon
                ))
                id_pasien = cursor.lastrowid

                # no_rm diturunkan dari id_pasien supaya tidak bentrok
                # walaupun ada baris yang pernah dihapus.
                no_rm_final = f"RM-{id_pasien:04d}"
                cursor.execute(
                    "SELECT id_pasien FROM pasien WHERE no_rm = %s AND id_pasien <> %s LIMIT 1",
                    (no_rm_final, id_pasien)
                )
                if cursor.fetchone():
                    no_rm_final = f"RM-{id_pasien:04d}-{id_pasien}"

                cursor.execute(
                    "UPDATE pasien SET no_rm = %s WHERE id_pasien = %s",
                    (no_rm_final, id_pasien)
                )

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

                # Satu obat hanya boleh muncul sekali per resep (UNIQUE id_resep, id_obat)
                gabungan_obat = {}
                for item in daftar_obat:
                    id_obat = int(item["id_obat"])
                    if id_obat in gabungan_obat:
                        gabungan_obat[id_obat]["jumlah"] += int(item.get("jumlah") or 1)
                    else:
                        gabungan_obat[id_obat] = {
                            "dosis": item.get("dosis") or "-",
                            "frekuensi": item.get("frekuensi") or "-",
                            "durasi_hari": item.get("durasi_hari"),
                            "jumlah": int(item.get("jumlah") or 1),
                            "aturan_pakai": item.get("aturan_pakai")
                        }

                query_detail = """
                    INSERT INTO detail_resep
                        (id_resep, id_obat, dosis, frekuensi, durasi_hari, jumlah, aturan_pakai)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                """
                for id_obat, detail in gabungan_obat.items():
                    cursor.execute(query_detail, (
                        id_resep,
                        id_obat,
                        detail["dosis"],
                        detail["frekuensi"],
                        detail["durasi_hari"],
                        detail["jumlah"],
                        detail["aturan_pakai"]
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

        except Exception:
            if koneksi and koneksi.is_connected():
                koneksi.rollback()
            raise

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
