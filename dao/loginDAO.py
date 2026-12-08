from mysql.connector import Error

from model.dokter import Dokter
from config.database import Database


class LoginDAO:
    def __init__(self):
        self.db = Database()

    def cek_login_user(self, username: str, password: str) -> Dokter | None:
        koneksi = None
        cursor = None
        try:
            koneksi = self.db._getConnection()
            cursor = koneksi.cursor(dictionary=True, buffered=True)

            query_cek = """
                SELECT id_dokter, nama_dokter, username
                FROM dokter
                WHERE BINARY username = %s AND BINARY password = %s
                LIMIT 1
            """
            cursor.execute(query_cek, (username, password))
            baris = cursor.fetchone()

            if not baris:
                return None

            return Dokter(
                id_dokter=baris["id_dokter"],
                nama_dokter=baris["nama_dokter"],
                username=baris["username"]
            )
        except Error as e:
            raise Exception(f"Terjadi kesalahan database saat login: {e}")

        finally:
            if cursor:
                cursor.close()
            if koneksi and koneksi.is_connected():
                koneksi.close()


# Alias lama agar import yang sudah ada tetap berjalan.
Pasien = LoginDAO
