from mysql.connector import Error
from model.pasien_model import ModelPasien
from config.database import Database


class DokterDao:
    def __init__(self):
        self.db = Database()

    def add_pasien(self, nama, jenis_kelamin, tanggal_lahir, no_telepon, alamat, diagnosis, keluhan) -> DokterDao | None:
        koneksi = None
        cursor = None

        try:
            koneksi = self.db._getConnection()
            cursor = koneksi.cursor()

            koneksi.start_transaction()
            query_cek = """SELECT * FROM pasien where id_pasien = %s OR no_rm = %s"""
            cursor.execute(query_cek("id_pasien", "no_rm"))
            pasien_ada = cursor.fetchone()
            if pasien_ada:
                id_pasien = pasien_ada["id_pasien"]
                no_rm_final = pasien_ada["no_rm"]
            else:
                cursor.execute("SELECT COALESCE(MAX(id_pasien), 0) + 1 AS next_id FROM pasien")
                next_id = cursor.fetchone()["next_id"]
                no_rm = f"RM-{next_id:04d}"

                query_add = (
                    "INSERT INTO pasien (no_rm, nama_pasien, tanggal_lahir, jenis_kelamin, alamat,no_hp) VALUES (%s, %s, %s, %s, %s)",
                    (no_rm, nama, tanggal_lahir, jenis_kelamin, alamat, no_telepon)
                )
                cursor.execute(
                    query_add, (
                        no_rm,
                        ModelPasien.nama,
                        ModelPasien.tanggal_lahir,
                        ModelPasien.jenis_kelamin,
                        ModelPasien.alamat,
                        ModelPasien.no_telepon
                    )
                )
                id_pasien = cursor.lastrowid
            # query input kunjungan 
            query_kunjungan = """INSERT INTO kunjungan (id_pasien, id_dokter, tanggal_kunjungan, diagnosis, keluhan)"""

        except Error as e:
            if koneksi and koneksi.is_connected():
                koneksi.rollback()
            raise Exception(f"Gagal memproses data pasien: {e}")
        finally:
            if cursor:
                cursor.close()
            if koneksi and koneksi.is_connected():
                koneksi.close()
