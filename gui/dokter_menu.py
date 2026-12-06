import tkinter as tk 
from tkinter import ttk, messagebox
from datetime import datetime
from dao.obatDAO import ObatDAO
from dao.dokterDAO import DokterDao
from model.pasien_model import ModelPasien
from model.kunjungan import ModelKunjungan

class DashboardDokter:
    def __init__(self,root ):
        self.root = root
        self.root.title("KLINIK SEHAT")
        self.root.geometry("1720x800")
        self.root.configure(bg="#F0F0F0")

        # data dibawah nanti diganti dengan connect database
        self.obat_dao = ObatDAO()
        self.dokter_dao = DokterDao()
        self.data_pasien = []
        self.daftar_obat =[]
        self.pasien_terpilih = None
        self.obat_terpilih = None
        self.id_dokter_login = 1

        self._configure_style()
        self._build_dashboard()
        self.isi_combobox_obat()
    def _configure_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "TFrame",
            background= "#F0F0F0"
        )
        style.configure(
            "logout.TButton",
            font=("Segoe UI",15,"bold"),
            foreground="black", background="#FF2727"
        )
        style.configure(
            "TLabelframe",
            background="#F0F0F0"
        )
        # Style khusus untuk teks judul LabelFrame (otomatis terpakai)
        style.configure(
            "TLabelframe.Label",
            font=("Arial", 15, "bold"),
            background="#F0F0F0"
        )
        style.configure(
            "subtitle.TLabel",
            font=("Arial",15), foreground="black", background="#F0F0F0"
        )
        style.configure(
            "radio_button.TRadiobutton",
            background= "#f0f0f0",
            foreground="black",
            font=("Arial",12)
        )
        style.configure(
            "allentry.TEntry",
            font=("Arial",12),
            padding= (15,0)
        )
        style.configure(
            "sub_entry.TEntry",
            font=("Arial",12),
            padding= (0,10,0,30),
            relief= "solid"
        )
    # build dashboard dokter

    def _build_dashboard(self):
        header_frame = tk.Frame(
            self.root,
            bg="#F0F0F0",
            pady= 10,
            padx=15
        )
        header_frame.pack(fill="both")

        tk.Label(
            header_frame,text="KLINIK SEHAT", font=("Arial",22,"bold"),background="#f0f0f0"
        ).pack(side="left")
        self.button_logout = ttk.Button(
            header_frame,style="logout.TButton",text="LogOut",cursor="hand2"
        )
        self.button_logout.pack(side="right")

        # main frame untuk isian data pasien 
        main_frame = tk.Frame(self.root, bg="#F0F0F0", padx=15, pady=5)
        main_frame.pack(fill="both",expand=True)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(0, weight=1)

        left_group = ttk.LabelFrame(
            main_frame,
            text="Input Data Pasien",
            padding=(15, 10)
        )
        left_group.grid(row=0, column= 0, sticky="nsew", padx=(0,8))
        left_group.columnconfigure(1, weight=1)

        ttk.Label(
            left_group,
            style="subtitle.TLabel",
            text="Nama Pasien"
        ).grid(row=0, column=0,sticky="ew",pady=6, padx=(10,0))

        self.nama_pasien = ttk.Entry(
            left_group,
            style="allentry.TEntry",
            font=("Segoe IU", 10),
        )
        self.nama_pasien.grid(row= 0,column=1, sticky="ew", pady=6,padx=(10,0))

        # radio button jenis kelamin
        ttk.Label(
            left_group,
            style="subtitle.TLabel",
            text="Jenis Kelamin"
        ).grid(row=1, column=0,sticky="ew",pady=6, padx=(10,0))

        self.var_jk = tk.StringVar(value="laki-laki")
        jk_frame = ttk.Frame(left_group)
        jk_frame.grid(row=1, column=1, sticky="ew", pady=6, padx=(10,0))

        ttk.Radiobutton(
            jk_frame,
            text="laki-laki",
            style="radio_button.TRadiobutton",
            variable=self.var_jk,
            value="L"
        ).pack(side="left",padx=(0, 15))
        ttk.Radiobutton(jk_frame, text="Perempuan", style="radio_button.TRadiobutton",variable=self.var_jk, value="P").pack(side="left")
        # tanggal lahir
        ttk.Label(
            left_group,
            style="subtitle.TLabel",
            text="Tanggal Lahir"
        ).grid(row=2,column=0,sticky="ew",padx=(10,0),pady="6")
        self.tanggal_lahir = ttk.Entry(
            left_group,
            style="allentry.TEntry",
            width=40
        )
        self.tanggal_lahir.insert(0, "DD/MM/YYYY")
        self.tanggal_lahir.bind("<FocusIn>", lambda e: self.clear_placeholder(self.tanggal_lahir, "DD/MM/YYYY"))
        self.tanggal_lahir.grid(row=2, column=1, sticky="ew", pady=6, padx= (10,0))


        # Label dan entry no telepon 
        ttk.Label(
            left_group,
            style="subtitle.TLabel",
            text="No Telepon",
        ).grid(row=3, column=0,sticky="ew",pady=6,padx=(10,0))

        self.no_telepon = ttk.Entry(
            left_group,
            style="allentry.TEntry",
            width=40
        )
        self.no_telepon.grid(row=3, column=1, sticky="ew", padx=(10,0),pady=6)

        # label alamat dan entry alamat
        ttk.Label(
            left_group,
            style="subtitle.TLabel",
            text="Alamat"
        ).grid(row= 4, column=0, sticky="ew", pady=6, padx=(10,0))
        self.alamat_pasien = ttk.Entry(
            left_group,
            style="allentry.TEntry",
            width=40
        )
        self.alamat_pasien.grid(row=4, column=1,sticky="ew", padx=(10,0),pady=6)


        # entry dan label diagnosis
        ttk.Label(
            left_group,
            style="subtitle.TLabel",
            text="Diagnosis",
        ).grid(row=5, column=0, sticky="ew", padx=(10,0),pady=6)

        self.entry_diagnosis = tk.Text(
            left_group,
            width=40
        )
        self.entry_diagnosis.grid(row=5, column=1, sticky="ew", padx=(10,0), pady=6)

        # entry dan label keluhan 
        ttk.Label(
            left_group,
            style="subtitle.TLabel",
            text="Keluhan",
        ).grid(row=6, column=0, sticky="ew", padx=(10,0),pady=6)

        self.entry_keluhan = tk.Text(
            left_group,
            width=40
        )
        self.entry_keluhan.grid(row=6, column=1, sticky="ew", padx=(10,0), pady=6)

        left_group.rowconfigure(5, weight=1)
        left_group.rowconfigure(6, weight=1)

        # button simpan data
        btn_left_frame = ttk.Frame(left_group)
        btn_left_frame.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(15, 5))
        
        btn_simpan = tk.Button(
            btn_left_frame, text="💾 Simpan Data Pasien", bg="#2B78A8", fg="white",
            font=("Segoe UI", 10, "bold"), relief="flat", padx=15, pady=6, cursor="hand2",
            command=self.input_data
        )
        btn_simpan.pack(side="left")

        btn_reset = tk.Button(
            btn_left_frame, text="Reset", bg="#E0E0E0", fg="#333333",
            font=("Segoe UI", 10), relief="groove", padx=20, pady=5, cursor="hand2",
            command=self.reset_form
        )
        btn_reset.pack(side="right")

        right_frame = ttk.Frame(main_frame)
        right_frame.grid(row=0,column=1, sticky="nesw", padx=(8,0))
        right_frame.columnconfigure(0, weight=1)
        right_frame.rowconfigure(0, weight=1)
        right_frame.rowconfigure(1, weight=1)

        top_right_group = ttk.LabelFrame(right_frame, text= "Cari Pasien", padding=(12,8))
        top_right_group.grid(row=0, column=0,sticky="nsew", pady=(0,10))
        top_right_group.columnconfigure(0, weight=1)
        top_right_group.rowconfigure(1,weight=1)

        cari_pasien_frame = ttk.Frame(top_right_group)
        cari_pasien_frame.grid(row= 0, column=0, sticky="ew", pady=(0, 10))
        cari_pasien_frame.columnconfigure(0, weight=1)

        # entry cari pasien 
        self.entry_cari_pasien = ttk.Entry(
            cari_pasien_frame,
            style="allentry.TEntry",

        )
        self.entry_cari_pasien.grid(row=0, column=0, sticky="ew", padx=(0,8))
        btn_cari_pasien = tk.Button(
            cari_pasien_frame,
            text="cari",
            bg= "white",
            font=("Arial",12,"bold"),
            padx= 12,
            pady=2,cursor="hand2"
        )
        btn_cari_pasien.grid(row=0, column=1)

        tree_pasien_frame = ttk.Frame(top_right_group)
        tree_pasien_frame.grid(row=1, column=0, sticky="nsew")
        tree_pasien_frame.columnconfigure(0, weight=1)
        tree_pasien_frame.rowconfigure(0, weight=1)

        # untuk mengatur nama heading colom pada treeview
        cols_pasien = ("No","Nama","Jenis Kelamin","Tanggal Lahir","No. HP","Alamat"," Diagnosis", "Keluhan")

        # treeview pasien 
        self.tree_pasien = ttk.Treeview(
            tree_pasien_frame,
            columns=cols_pasien,
            show="headings",
            height=6
        )
        lebar_kolom = [35, 110, 80, 85, 100, 120,100,140]
        for col, width in zip(cols_pasien, lebar_kolom):
            self.tree_pasien.heading(col, text=col)
            self.tree_pasien.column(col, width=width, minwidth=width)

        # membuat scroll pasien 
        scroll_y_pasien = ttk.Scrollbar(
            tree_pasien_frame,
            orient="vertical"
        )
        scroll_x_pasien = ttk.Scrollbar(
            tree_pasien_frame,
            orient="horizontal"
        )

        self.tree_pasien.grid(row=0, column=0, sticky="nsew")
        scroll_y_pasien.grid(row=0, column=1, sticky="ns")
        scroll_x_pasien.grid(row=1, column=0, sticky="ew")


        # pencarian obat 
        bottom_right_group = ttk.LabelFrame(
            right_frame,
            text="Pencarian Obat dan Resep",
            padding=(12,8)
        )
        bottom_right_group.grid(row=1,column=0, sticky="nsew")
        bottom_right_group.columnconfigure(0, weight=1)
        bottom_right_group.rowconfigure(1, weight=1)

        # label dan entry cari obat 
        obat_input_frame = ttk.Frame(bottom_right_group)
        obat_input_frame.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        obat_input_frame.columnconfigure(0, weight=1)
        ttk.Label(
            obat_input_frame,
            text="Cari Obat",
            font=("Arial",9,"bold"),
            background="white"
        ).grid(row=0, column=0, sticky="w",padx=(15, 0))
        ttk.Label(
            obat_input_frame,
            text="Jumlah",
            font=("Arial",9,"bold"),
            background="white"
        ).grid(row=0, column=2, sticky="w", padx=(10,0))
        ttk.Label(
            obat_input_frame,
            text="Jenis",
            font=("Arial",9,"bold"),
            background="white"
        ).grid(row=0, column=3, sticky="w",padx=(10,0))

        # combobox  input obat 
        self.combo_obat = ttk.Combobox(
            obat_input_frame, values=self.daftar_obat, 
            font=("Arial", 10),
            width=22,
            postcommand=self.isi_combobox_obat
        )
        self.combo_obat.set("Nama Obat ...")
        self.combo_obat.bind("<FocusIn>", lambda e: self.clear_placeholder(self.combo_obat, "Nama Obat ..."))
        self.combo_obat.bind("<<ComboboxSelected>>", self.pilih_obat)
        self.combo_obat.bind("<Return>", lambda e: self.cari_obat())
        self.combo_obat.grid(row=1, column=0, sticky="ew", padx=(0, 6))

        # button cari obat
        btn_cari_obat = tk.Button(
            obat_input_frame, text="🔍 Cari Obat", bg="#E1E1E1", fg="#222222",
            font=("Segoe UI", 9, "bold"), relief="groove", padx=8, pady=2, cursor="hand2",
            command=self.cari_obat
        )
        btn_cari_obat.grid(row=1, column=1)

        self.spin_jumlah = ttk.Spinbox(
            obat_input_frame,
            from_=1, to=100, width=5, font=("Arial",10)
        )
        self.spin_jumlah.set(1)
        self.spin_jumlah.grid(row=1, column=2, padx=(10,0))

        # combobox jenis obat
        self.combo_jenis = ttk.Combobox(
            obat_input_frame, values=["Tablet", "Kapsul", "Sirup", "Drop", "Salep"],
            state="readonly", width=10, font=("Segoe UI", 10),
        )
        self.combo_jenis.set("Tablet")
        self.combo_jenis.grid(row=1, column=3, padx=(10, 0))

        # treeview tampilan daftar resep
        tree_resep_frame = ttk.Frame(bottom_right_group)
        tree_resep_frame.grid(row=1, column=0, sticky="nsew")
        tree_resep_frame.columnconfigure(0, weight=1)
        tree_resep_frame.rowconfigure(0, weight=1)
        cols_resep = ("Nama Obat", "Jumlah", "Satuan", "Dosis/Aturan Pakai")
        self.tree_resep = ttk.Treeview(tree_resep_frame, columns=cols_resep, show="headings", height=5)
        for col, width in zip(cols_resep, [180, 70, 80, 160]):
            self.tree_resep.heading(col, text=col)
            self.tree_resep.column(col, width=width)
        scroll_y_resep = ttk.Scrollbar(tree_resep_frame, orient="vertical")
        self.tree_resep.grid(row=0, column=0, sticky="nsew")
        scroll_y_resep.grid(row=0, column=1, sticky="ns")

        # button simpan resep
        btn_resep_frame = ttk.Frame(bottom_right_group)
        btn_resep_frame.grid(row=2, column=0, sticky="ew", pady=(10, 2))

        btn_tambah_resep = tk.Button(
            btn_resep_frame, text="➕ Tambah ke Resep", bg="#2E7D32", fg="white",
            font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=5, cursor="hand2",
            command=self.tambah_ke_resep
        )
        btn_tambah_resep.pack(side="left")

        btn_panggil_pasien = tk.Button(
            btn_resep_frame, text="Panggil Pasien", bg="#2E7D32", fg="white",
            font=("Segoe UI", 9, "bold"), relief="flat", padx=12, pady=5, cursor="hand2",
        )
        btn_panggil_pasien.pack(side="left")
        # button tampilkan resep 
        btn_cetak_resep = tk.Button(
            btn_resep_frame,
            text="cetak resep",
            bg= "white",
            fg="black",
            padx=12, 
            pady=4,
            cursor="hand2"
            
        )
        btn_cetak_resep.pack(side="right")


    #  fungsi button dan isian 
    def isi_combobox_obat(self):
        self.daftar_obat = self.obat_dao.get_all_obat()
        nama_saja = [obat.nama_obat for obat in self.daftar_obat]
        self.combo_obat["values"] = nama_saja

    def cari_obat(self):
        keyword = self.combo_obat.get().strip()

        if not keyword or keyword == "Nama Obat ...":
            self.isi_combobox_obat()
        else:
            self.daftar_obat = self.obat_dao.search_obat(keyword)
            self.combo_obat["values"] = [obat.nama_obat for obat in self.daftar_obat]

        if not self.daftar_obat:
            self.obat_terpilih = None
            messagebox.showinfo("Info", f"Obat '{keyword}' tidak ditemukan.")
            return

        # Jika hanya ketemu 1 obat, langsung pilih otomatis & pindah ke Spinbox jumlah
        if len(self.daftar_obat) == 1:
            self.combo_obat.set(self.daftar_obat[0].nama_obat)
            self.pilih_obat()
        else:
            # Jika ketemu beberapa obat, buka daftar dropdown-nya di layar
            self.combo_obat.focus_set()
            self.root.tk.call("ttk::combobox::Post", self.combo_obat)

    def pilih_obat(self, event=None):
        nama_dipilih = self.combo_obat.get()
        obat_ketemu = next((o for o in self.daftar_obat if o.nama_obat == nama_dipilih), None)

        if obat_ketemu:
            self.obat_terpilih = obat_ketemu
            self.combo_jenis.set(self.obat_terpilih.satuan)
            self.spin_jumlah.set(1)
            self.spin_jumlah.focus()

    def tambah_ke_resep(self):
        # Antisipasi jika dokter mengetik nama persis obat tanpa klik dropdown
        if self.obat_terpilih is None:
            self.pilih_obat()
            if self.obat_terpilih is None:
                messagebox.showwarning("Peringatan", "Pilih obat terlebih dahulu!")
                return

        obat = self.obat_terpilih
        item_id = str(obat.id_obat)
        jumlah_baru = int(self.spin_jumlah.get())
        jenis = self.combo_jenis.get()

        if self.tree_resep.exists(item_id):
            data_lama = self.tree_resep.item(item_id, "values")
            jumlah_total = int(data_lama[1]) + jumlah_baru
            self.tree_resep.item(
                item_id,
                values=(obat.nama_obat, jumlah_total, jenis, obat.dosis)
            )
        else:
            self.tree_resep.insert(
                "",
                tk.END,
                iid=item_id,
                values=(obat.nama_obat, jumlah_baru, jenis, obat.dosis)
            )

        # Reset pilihan & kembalikan daftar lengkap obat untuk input berikutnya
        self.obat_terpilih = None
        self.combo_obat.set("Nama Obat ...")
        self.spin_jumlah.set(1)
        self.isi_combobox_obat()
    def input_data(self):
        # 1. Ambil nilai dari widget GUI
        nama = self.nama_pasien.get().strip()
        jk = self.var_jk.get()
        tgl_raw = self.tanggal_lahir.get().strip()
        no_hp = self.no_telepon.get().strip()
        alamat = self.alamat_pasien.get().strip()
        diagnosis = self.entry_diagnosis.get("1.0", "end-1c").strip()
        keluhan = self.entry_keluhan.get("1.0", "end-1c").strip()

        # 2. Validasi dasar agar tidak menyimpan data kosong
        if not nama or not diagnosis or not keluhan:
            messagebox.showwarning("Peringatan", "Nama pasien, diagnosis, dan keluhan wajib diisi!")
            return

        # 3. Konversi format tanggal DD/MM/YYYY -> YYYY-MM-DD (format DATE MySQL)
        try:
            tgl_mysql = datetime.strptime(tgl_raw, "%d/%m/%Y").strftime("%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Format Salah", "Tanggal lahir harus berformat DD/MM/YYYY (contoh: 15/08/2000)")
            return

        # 4. Ambil semua obat yang sudah ditambahkan ke tabel self.tree_resep
        daftar_obat = []
        for item_id in self.tree_resep.get_children():
            nilai = self.tree_resep.item(item_id, "values")
            daftar_obat.append({
                "id_obat": int(item_id),   # Diambil dari iid Treeview
                "nama_obat": nilai[0],
                "jumlah": int(nilai[1]),
                "satuan": nilai[2],
                "dosis": nilai[3]
            })

        # 5. Bungkus data ke objek ModelPasien & ModelKunjungan
        pasien_obj = ModelPasien(
            id_pasien=self.pasien_terpilih.id_pasien if self.pasien_terpilih else None,
            no_rm=self.pasien_terpilih.no_rm if self.pasien_terpilih else None,
            nama=nama,
            jenis_kelamin=jk,
            tanggal_lahir=tgl_mysql,
            no_telepon=no_hp,
            alamat=alamat
        )

        kunjungan_obj = ModelKunjungan(
            id_pasien=pasien_obj.id_pasien,
            id_dokter=self.id_dokter_login,  # Pastikan atribut ini diterima dari LoginDokter
            diagnosis=diagnosis,
            keluhan=keluhan
        )

        # 6. Kirim semua ke DokterDao dalam 1 transaksi
        try:
            hasil = self.dokter_dao.simpan_pemeriksaan(pasien_obj, kunjungan_obj, daftar_obat)
            messagebox.showinfo(
                "Berhasil",
                f"Data pemeriksaan tersimpan!\nNo. RM: {hasil['no_rm']}"
            )
            self.reset_form()
        except Exception as e:
            messagebox.showerror("Error Database", str(e))

    def reset_form(self):
        self.pasien_terpilih = None
        self.obat_terpilih = None
        self.nama_pasien.delete(0, tk.END)
        self.var_jk.set("laki-laki")
        self.tanggal_lahir.delete(0, tk.END)
        self.tanggal_lahir.insert(0, "DD/MM/YYYY")
        self.no_telepon.delete(0, tk.END)
        self.alamat_pasien.delete(0, tk.END)
        self.entry_diagnosis.delete("1.0", tk.END)
        self.entry_keluhan.delete("1.0", tk.END)
        self.combo_obat.set("Nama Obat ...")
        self.spin_jumlah.set(1)

        # Kosongkan isi tabel resep
        for item in self.tree_resep.get_children():
            self.tree_resep.delete(item)

    def clear_placeholder(self, entry, placeholder):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)