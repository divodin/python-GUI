from mysql.connector import Error
from model.dokter import Dokter
from config.database import Database


class Pasien:
    def __init__(self):
        self.db = Database()

    def cek_login_user(self, username, password) -> Dokter | None:
        koneksi = None
        cursor = None
        try:
            koneksi = self.db._getConnection()
            cursor = koneksi.cursor(dictionary= True,buffered=True)
            koneksi.start_transaction()

            query_cek = """SELECT id_dokter, nama_dokter, username FROM dokter WHERE BINARY username = %s AND BINARY password = %s"""

            cursor.execute(query_cek, (username,password))
            baris = cursor.fetchone()
            if not baris:
                koneksi.rollback()
                return None

            cursor.execute(query_cek, (str(username), (str(password))))
            koneksi.commit()

            return Dokter(
                id_dokter=baris["id_dokter"],
                nama_dokter=baris["nama_dokter"],
                username=baris["username"]
            )
        except Error as e:
            # 6. JIKA TERJADI ERROR DI TENGAH JALAN: Batalkan semua perubahan!
            if koneksi and koneksi.is_connected():
                koneksi.rollback()
            raise Exception(f"Terjadi kesalahan database saat login: {e}")

        finally:
            if cursor:
                cursor.close()
            if koneksi and koneksi.is_connected():
                koneksi.close()