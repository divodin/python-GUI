
import tkinter as tk
from tkinter import ttk, messagebox

class LoginDokter:

    # 1. Inisialisasi aplikasi
    def __init__(self, root):
        self.root = root

        # Konfigurasi window
        self.root.title("Login Dokter")
        self.root.geometry("500x500")
        self.root.configure(bg="white")

        # Panggil fungsi
        self._configure_style()
        self._login_form()

    # 2. Mengatur tampilan
    def _configure_style(self):
        style =ttk.Style()
        style.configure(
            "mainFrame.TFrame",
            background= "white"
        )
        style.configure(
            "titleMain.TLabel",
            foreground="blue",
            background="white",
            font=("Arial",20,"bold"),
            padding=30
        )
        style.configure(
            "title.TLabel",
            background= "white",
            font= ("Arial",12,"bold"),
            padding=10,

        )

        style.configure(
            "form.TEntry",
            font=("Arial",10),
            height = 40,
            
        )

    # 3. Membuat frame dan komponen
    def _login_form(self):

        # Buat frame
        self.main_frame = ttk.Frame(
            self.root,
            padding=30,
            style="mainFrame.TFrame"
        )

        # Tempatkan frame
        self.main_frame.pack(expand=True)

        # Buat label
        ttk.Label(
            self.main_frame,
            style="titleMain.TLabel",
            text="Login Dokter"
        ).pack(anchor="center")

        # Buat input

        # input username 
        ttk.Label(
            self.main_frame,
            style="title.TLabel",
            text="Username"
        ).pack(anchor="w")

        self.username = ttk.Entry(
            self.main_frame,
            text="masukkan username",
            width=40
        )
        self.username.pack()
        # input password
        ttk.Label(
            self.main_frame,
            style="title.TLabel",
            text="Password"
        ).pack(anchor="w")
        self.password =ttk.Entry(
            self.main_frame,
            style="form.TEntry",
            width=40
        )
        self.password.pack()

        # Buat tombol
        ttk.Button(
            self.main_frame,
            text="Login",
        ).pack(pady=20,padx=10)