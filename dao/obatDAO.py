from mysql.connector import Error
from model.obat import Obat
from config.database import Database


class ObatDAO:
    def __init__(self):
        self.db = Database()

    def get_all_obat(self) -> list[Obat]:
        koneksi = None
        cursor = None
        try:
            koneksi = self.db._getConnection()
            cursor = koneksi.cursor(dictionary=True, buffered=True)

            query = "SELECT id_obat, kode_obat, nama_obat, satuan, dosis FROM obat ORDER BY nama_obat ASC"
            cursor.execute(query)
            hasil_baris = cursor.fetchall()

            daftar_obat = []
            for baris in hasil_baris:
                obat = Obat(
                    id_obat=baris["id_obat"],
                    kode_obat=baris["kode_obat"],
                    nama_obat=baris["nama_obat"],
                    satuan=baris["satuan"],
                    dosis=baris["dosis"]
                )
                daftar_obat.append(obat)

            return daftar_obat

        except Error as e:
            raise Exception(f"Terjadi kesalahan database saat mengambil data obat: {e}")

        finally:
            if cursor:
                cursor.close()
            if koneksi and koneksi.is_connected():
                koneksi.close()

    def search_obat(self, keyword: str) -> list[Obat]:
        koneksi = None
        cursor = None
        try:
            koneksi = self.db._getConnection()
            cursor = koneksi.cursor(dictionary=True, buffered=True)

            query = """
                SELECT id_obat, kode_obat, nama_obat, satuan, dosis
                FROM obat
                WHERE nama_obat LIKE %s OR kode_obat LIKE %s
                ORDER BY nama_obat ASC
            """
            pola = f"%{keyword}%"
            cursor.execute(query, (pola, pola))
            hasil_baris = cursor.fetchall()

            daftar_obat = []
            for baris in hasil_baris:
                obat = Obat(
                    id_obat=baris["id_obat"],
                    kode_obat=baris["kode_obat"],
                    nama_obat=baris["nama_obat"],
                    satuan=baris["satuan"],
                    dosis=baris["dosis"]
                )
                daftar_obat.append(obat)

            return daftar_obat

        except Error as e:
            raise Exception(f"Terjadi kesalahan database saat mencari obat: {e}")

        finally:
            if cursor:
                cursor.close()
            if koneksi and koneksi.is_connected():
                koneksi.close()