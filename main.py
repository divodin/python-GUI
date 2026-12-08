import tkinter as tk
from tkinter import messagebox

from config.database import Database
from model.schema import DatabaseSchema
from gui.dashboard_utama import MainDashboard


def main():

    try:
        db = Database()

        db.create_database_if_not_exists()

        # Pastikan database siap sebelum GUI dibuka
        schema = DatabaseSchema(db)
        schema.initialize()

    except Exception as e:
        # Tampilkan pesan yang jelas kalau MySQL belum jalan / konfigurasi salah
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "Koneksi Database Gagal",
            "Aplikasi tidak bisa terhubung ke MySQL.\n\n"
            f"Detail: {e}\n\n"
            "Periksa konfigurasi di config/database.py (host, user, password) "
            "dan pastikan server MySQL sudah berjalan."
        )
        root.destroy()
        return

    root = tk.Tk()
    app = MainDashboard(root)

    root.mainloop()


if __name__ == "__main__":
    main()
