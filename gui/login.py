
import tkinter as tk
from tkinter import ttk, messagebox
from dao.loginDAO import Pasien
from gui.dokter_menu import DashboardDokter




class LoginDokter:

    # 1. Inisialisasi aplikasi
    def __init__(self, parent,main_dashboard=None):
        self.root = tk.Toplevel(parent)
        self.root.grab_set()
        self.main_dashboard = main_dashboard

        # Konfigurasi window
        self.root.title("Login Dokter")
        self.root.geometry("500x500")
        self.root.configure(bg="white")

        # koneksi to database
        self.login_dao = Pasien()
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
            show="*",
            width=40
        )
        self.password.pack()

        # Buat tombol
        ttk.Button(
            self.main_frame,
            text="Login",
            command=self.login_action
        ).pack(pady=20,padx=10)


    # untuk logic ganti halaman 

    def login_action(self):
        username = self.username.get().strip()
        password = self.password.get().strip()

        if not username or not password:
            messagebox.showwarning("username dan password wajib diisi",parent=self.root)
            return
        try:
            # 4. PANGGIL FUNGSI CEK LOGIN DARI loginDAO.py (Baris 116 di fotomu)
            # (Ganti 'verifikasi_login' sesuai nama def fungsi di dalam dao/loginDAO.py)
            dokter = self.login_dao.cek_login_user(username, password)

            if dokter:
                messagebox.showinfo("Sukses", f"Selamat datang, {dokter.nama_dokter}!", parent=self.root)
                self.root.destroy()              # Tutup jendela login
                DashboardDokter(tk.Toplevel(),main_dashboard=self.main_dashboard)   # Buka halaman dokter_menu.py
            else:
                messagebox.showerror("Gagal", "Username atau password salah!", parent=self.root)
                self.username.delete(0, tk.END)
                self.password.delete(0, tk.END)

        except Exception as e:
            messagebox.showerror("Error", f"Terjadi kesalahan:\n{e}", parent=self.root)
            
            self.password.delete(0, tk.END)