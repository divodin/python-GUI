import mysql.connector 
from mysql.connector import Error

class Database :
    # konfigurasi database
    DB_HOST = "localhost"
    DB_PORT = 3306
    DB_USER = "rizal"
    DB_PASSWORD = "rizal2404"
    DB_NAME = "klinikberobat"


    def _getServerConnection(self):
        return mysql.connector.connect(
            host=self.DB_HOST,
            port=self.DB_PORT,
            user=self.DB_USER,
            password=self.DB_PASSWORD
        )
    def create_database_if_not_exists(self):
        koneksi = None
        cursor = None

        try:
            koneksi = self._getServerConnection()
            cursor = koneksi.cursor()

            sql = f"""
                CREATE DATABASE IF NOT EXISTS `{self.DB_NAME}`
                CHARACTER SET utf8mb4
                COLLATE utf8mb4_unicode_ci
            """

            cursor.execute(sql)

            print(f"Database {self.DB_NAME} siap digunakan.")

        except Error as e:
            print(f"Error membuat database: {e}")
            raise

        finally:
            if cursor:
                cursor.close()

            if koneksi and koneksi.is_connected():
                koneksi.close()

    # Membuat koneksi ke database aplikasi
    def _getConnection(self):
        try:
            koneksi = mysql.connector.connect(
                host=self.DB_HOST,
                port=self.DB_PORT,
                user=self.DB_USER,
                password=self.DB_PASSWORD,
                database=self.DB_NAME,
                charset="utf8mb4"
            )

            return koneksi

        except Error as e:
            print(f"Error koneksi database: {e}")
            raise

    # Menguji koneksi database
    def test_connection(self):
        koneksi = None

        try:
            koneksi = self._getConnection()

            print("Koneksi database berhasil!")
            return True

        except Error as e:
            print(f"Koneksi database gagal: {e}")
            return False

        finally:
            if koneksi and koneksi.is_connected():
                koneksi.close()