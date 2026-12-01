import tkinter as tk

from config.database import Database
from model.schema import DatabaseSchema
from gui.dokter_dashboard import DashboardDokter
# from gui.main_dashboard import MainDashboard


def main():

    db = Database()

    db.create_database_if_not_exists()


    # Pastikan database siap sebelum GUI dibuka
    schema = DatabaseSchema(db)
    schema.initialize()

    root = tk.Tk()
    app = DashboardDokter(root)

    root.mainloop()


if __name__ == "__main__":
    main()