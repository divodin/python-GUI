import tkinter as tk
from tkinter import ttk, messagebox

class DashboardDokter:
    def __init__(self, root):
        self.root = root
        self.root.title("Klinik Sehat Dashboard")
        self.root.geometry("1920x1080")
        self.root.minsize(720, 650)
        self.root.configure(bg="#CBDCFF")

        self._configure_style()
        self._build_dashboard_dokter()

    def _configure_style(self):
        style = ttk.Style()
        style.configure(
            "mf_dokter.TFrame",
            background= "#CBDCFF",
        )
        style.configure(
            "judul.TLabel",
            background= "#CBDCF",
            font=("Arial","bold"),
            foreground= "black"
        )

    def _build_dashboard_dokter(self):
        self.mf_dokter = ttk.Frame(
            self.root,
            style="mf_dokter.TFrame",
            padding=20
        )
        self.mf_dokter.pack(fill="both", expand=True)

        header = ttk.Frame(
            self.mf_dokter,
            style="mf_dokter.TFrame"
        )
        header.pack(
            fill="x",
            pady=(0, 35)
        )
        brand = ttk.Frame(
            header,
            style="App.TFrame"
        )
        brand.pack(side="left")
        # label logo atas
        ttk.Label(
            brand,
            text="KLINIK SEHAT",
            font=("Arial", 30, "bold"),
            foreground="black",
            background="#CBDCFF"
        ).pack(anchor="w")

        # button log out 
        self.logout_button = ttk.Button(
            header,
            text="Logout"
        )
        self.logout_button.pack(
            side="right"
        )