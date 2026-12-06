import tkinter as tk

from config.database import Database
from model.schema import DatabaseSchema
from gui.dashboard_utama import MainDashboard


def main():

    db = Database()

    db.create_database_if_not_exists()


    # Pastikan database siap sebelum GUI dibuka
    schema = DatabaseSchema(db)
    schema.initialize()

    root = tk.Tk()
    app = MainDashboard(root)

    root.mainloop()


if __name__ == "__main__":
    main()