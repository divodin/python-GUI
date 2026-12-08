import tkinter as tk
from tkinter import ttk, messagebox



class MainDashboard:
    def __init__(self, root):
        self.root = root

        self.root.title("Klinik Sehat Dashboard")
        self.root.geometry("1920x1080")

        self.root.minsize(720, 650)
        self.root.configure(bg="#CBDCFF")
        self.login_window = None
        self.jumlah_antrean = 0
        # objek untuk antrian
        self._configure_styles()
        self._build_dashboard()

    # konfigurasi tampilan
    def _configure_styles(self):
        style = ttk.Style()
        # untuk menentukan style bersih dan ada disemua perangkat
        style.theme_use("clam")
        style.configure(
            "App.TFrame",
            background="#DFE8FA"
        )
        style.configure(
            "Subtitle.TLabel",
            background="#DFE8FA",
            foreground="#64748B",
            font=("Arial", 15)
        )
        style.configure(
            "Card.TFrame",
            background="#FFFFFF"
        )
        style.configure(
            "Number.TLabel",
            background="white",
            foreground="blue",
            font=("Arial", 50, "bold")
        )
        style.configure(
            "CardTitle.TLabel",
            background="white",
            font=("Arial", 15)
        )
        style.configure(
            "Primary.TButton",
            background="#00779E",
            foreground="white",
            font=("Arial", 13, "bold"),
            padding=(25, 12)
        )
        style.configure(
            "Secondary.TButton",
            font=("Arial", 15, "bold"),
            padding=(40, 20)
        )
        style.configure(
            "Treeview",
            rowheight=32,
            font=("Arial", 10)
        )
        style.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold")
        )
        style.configure(
            "Title.TLabel",
            font=("Arial", 30, "bold"),
            background="#DFE8FA"
        )
        style.configure(
            "CardNumber.TLabel",
            background="white",
            foreground="#14213D",
            font=("Arial", 36, "bold")
        )

    # build dashboard
    def _build_dashboard(self):
        self.main_frame = ttk.Frame(
            self.root,
            style="App.TFrame",
            padding=25
        )
        self.main_frame.pack(
            fill="both",
            expand=True
        )
        # header
        header = ttk.Frame(
            self.main_frame,
            style="App.TFrame"
        )
        header.pack(
            fill="x",
            pady=(0, 35)
        )
        # logo dan nama klinik
        brand = ttk.Frame(
            header,
            style="App.TFrame"
        )
        brand.pack(side="left")

        ttk.Label(
            brand,
            text="KLINIK SEHAT",
            font=("Arial", 30, "bold"),
            foreground="#00779E",
            background="#DFE8FA"
        ).pack(anchor="w")

        # label kecil
        ttk.Label(
            brand,
            style="Subtitle.TLabel",
            text="semoga sehat dan tidak kembali",
        ).pack(anchor="w")

        # tombol ambil antrian
        ttk.Label(
            self.main_frame,
            text="Dashboard Antrean",
            style="Title.TLabel",
        ).pack(anchor="w")

        ttk.Label(
            self.main_frame,
            text="silahkan ambil nomor antrian untuk mendapatkan pelayanan",
            style="Subtitle.TLabel"
        ).pack(
            anchor="w",
            pady=(5, 30)
        )
        # tombol login untuk dokter
        self.login_button = ttk.Button(
            header,
            text="Login Dokter",
            style="Primary.TButton",
            command=self.login_action
        )
        self.login_button.pack(side="right", anchor="e")

        # display antrean diambil dan dipanggil
        cards = ttk.Frame(
            self.main_frame,
            style="App.TFrame"
        )
        cards.pack(
            fill="x",
            pady=(0, 25)
        )
        cards.columnconfigure(0, weight=2)
        cards.columnconfigure(1, weight=1)

        # card yang sedang dilayani
        self.kartu_sekarang = ttk.Frame(
            cards,
            style="Card.TFrame",
            padding=25
        )
        self.kartu_sekarang.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=(0, 12)
        )
        ttk.Label(
            self.kartu_sekarang,
            text="NOMOR SEDANG DILAYANI",
            style="CardTitle.TLabel",
            background="white"
        ).pack(anchor="w")

        self.nomor_label_sekarang = ttk.Label(
            self.kartu_sekarang,
            text="-",
            style="Number.TLabel"
        )
        self.nomor_label_sekarang.pack(
            anchor="w",
            pady=(15, 5)
        )
        self.status_label_sekarang = ttk.Label(
            self.kartu_sekarang,
            text="belum ada antrean dipanggil",
            style="CardTitle.TLabel"
        )
        self.status_label_sekarang.pack(anchor="w")

        # card jumlah antrian
        self.antrian_menunggu = ttk.Frame(
            cards,
            style="Card.TFrame",
            padding=30
        )
        self.antrian_menunggu.grid(
            row=0,
            column=1,
            sticky="nsew"
        )
        ttk.Label(
            self.antrian_menunggu,
            text="JUMLAH ANTREAN",
            style="CardTitle.TLabel"
        ).pack(anchor="w")

        self.label_hitung_antrian = ttk.Label(
            self.antrian_menunggu,
            text="0",
            style="CardNumber.TLabel"
        )
        self.label_hitung_antrian.pack(
            anchor="w",
            pady=(15, 5)
        )

        # tombol ambil antrean
        action_frame = ttk.Frame(
            self.main_frame,
            style="App.TFrame"
        )
        action_frame.pack(
            fill="x",
            pady=(0, 30)
        )
        self.antrian_button = ttk.Button(
            action_frame,
            text="Ambil Antrean",
            style="Secondary.TButton",
            command=self.ambil_antrean
        )
        self.antrian_button.pack(side="left")

        # card pack antrean
        panel_antrian = ttk.Frame(
            self.main_frame,
            style="Card.TFrame",
            padding=30
        )
        panel_antrian.pack(
            fill="both",
            expand=True
        )
        ttk.Label(
            panel_antrian,
            text="Antrean dipanggil",
            font=("Arial", 15, "bold"),
            foreground="#00779E",
            background="white"
        ).pack(anchor="w", pady=(0, 15))
        kolom = ("nomor", "status")

        self.tabel_antrean = ttk.Treeview(
            panel_antrian,
            columns=kolom,
            show="headings",
            height=8
        )
        self.tabel_antrean.heading(
            "nomor",
            text="nomor antrean"
        )
        self.tabel_antrean.heading(
            "status",
            text="status"
        )

        self.tabel_antrean.column(
            "nomor",
            width=200,
            anchor="center"
        )
        self.tabel_antrean.column(
            "status",
            width=200,
            anchor="center"
        )
        self.tabel_antrean.pack(
            fill="both",
            expand=True
        )


#  kumpulan function action nanti harus dipindah ke folder controller

    def login_action(self):
        try:
            if self.login_window is not None:
                try:
                    masih_terbuka = bool(self.login_window.root.winfo_exists())
                except tk.TclError:
                    masih_terbuka = False

                if masih_terbuka:
                    self.login_window.root.lift()
                    self.login_window.root.focus()
                    return
                self.login_window = None

            from gui.login import LoginDokter
            self.login_window = LoginDokter(self.root, main_dashboard = self)
        except ImportError:
            messagebox.showerror("Error", "File login tidak ditemukan.")
        except Exception as e:
            messagebox.showerror("Error", f"Gagal membuka halaman login:\n{e}")

    def ambil_antrean(self):
        try:
            self.jumlah_antrean += 1
            self.label_hitung_antrian.config(text=str(self.jumlah_antrean))

            format_nomor = f"A-{self.jumlah_antrean:03d}"
            self.tabel_antrean.insert("", "end", values=(format_nomor, "Menunggu"))
        except Exception as e:
            messagebox.showerror("Error", f"Antrian tidak bisa diambil:\n{e}")
    def panggil_antrean_berikutnya(self) -> str | None:
        # 1. Jika masih ada yang statusnya "Sedang Dilayani", kembalikan nomor itu
        for item in self.tabel_antrean.get_children():
            nomor, status = self.tabel_antrean.item(item, "values")
            if status == "Sedang Dilayani":
                return nomor

        # 2. Jika belum ada, panggil baris pertama yang statusnya "Menunggu"
        for item in self.tabel_antrean.get_children():
            nomor, status = self.tabel_antrean.item(item, "values")
            if status == "Menunggu":
                self.tabel_antrean.item(item, values=(nomor, "Sedang Dilayani"))
                self.nomor_label_sekarang.config(text=nomor)
                self.status_label_sekarang.config(text=f"Nomor {nomor} sedang diperiksa dokter")
                return nomor

        return None
    def selesaikan_antrean_sekarang(self):
        # Hapus baris yang berstatus "Sedang Dilayani" dari tabel antrean
        for item in self.tabel_antrean.get_children():
            nomor, status = self.tabel_antrean.item(item, "values")
            if status == "Sedang Dilayani":
                self.tabel_antrean.delete(item)
                break

        self.nomor_label_sekarang.config(text="-")
        self.status_label_sekarang.config(text="belum ada antrean dipanggil")