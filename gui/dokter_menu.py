import tkinter as tk 
from tkinter import ttk
from datetime import datetime
from dao.obatDAO import ObatDAO

class DashboardDokter:
    def __init__(self,root ):
        self.root = root
        self.root.title("KLINIK SEHAT")
        self.root.geometry("1720x800")
        self.root.configure(bg="#F0F0F0")

        # data dibawah nanti diganti dengan connect database
        self.obat_dao = ObatDAO()
        self.data_pasien = []
        self.daftar_obat =[]
        self.pasien_terpilih = None
        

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
            value="laki-laki"
        ).pack(side="left",padx=(0, 15))
        ttk.Radiobutton(jk_frame, text="Perempuan", style="radio_button.TRadiobutton",variable=self.var_jk, value="Perempuan").pack(side="left")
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

        self.entry_diagnosis = tk.Text(
            left_group,
            width=40
        )
        self.entry_diagnosis.grid(row=6, column=1, sticky="ew", padx=(10,0), pady=6)

        left_group.rowconfigure(5, weight=1)
        left_group.rowconfigure(6, weight=1)

        # button simpan data
        btn_left_frame = ttk.Frame(left_group)
        btn_left_frame.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(15, 5))
        
        btn_simpan = tk.Button(
            btn_left_frame, text="💾 Simpan Data Pasien", bg="#2B78A8", fg="white",
            font=("Segoe UI", 10, "bold"), relief="flat", padx=15, pady=6, cursor="hand2",
        )
        btn_simpan.pack(side="left")

        btn_reset = tk.Button(
            btn_left_frame, text="Reset", bg="#E0E0E0", fg="#333333",
            font=("Segoe UI", 10), relief="groove", padx=20, pady=5, cursor="hand2",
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
        self.combo_obat.bind("<<ComboboxSelected>>", self.langsung_tambah_ke_tabel)
        self.combo_obat.grid(row=1, column=0, sticky="ew", padx=(0, 6))

        # button cari obat
        btn_cari_obat = tk.Button(
            obat_input_frame, text="🔍 Cari Obat", bg="#E1E1E1", fg="#222222",
            font=("Segoe UI", 9, "bold"), relief="groove", padx=8, pady=2, cursor="hand2",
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
        try:
            self.daftar_obat = self.obat_dao.get_all_obat()
            print("1. JUMLAH OBAT DARI DB:", len(self.daftar_obat))
            nama_saja = [obat.nama_obat for obat in self.daftar_obat]
            print("2. ISI LIST NAMA:", nama_saja)
            self.combo_obat["values"] = nama_saja
        except Exception as e:
            print("ERROR SAAT AMBIL OBAT:", e)

    def langsung_tambah_ke_tabel(self, event):
        posisi = self.combo_obat.current()
        if posisi != -1:
            obat = self.daftar_obat[posisi]
            item_id = str(obat.id_obat)
            jumlah_baru = int(self.spin_jumlah.get())

            # Otomatis set Combobox Jenis mengikuti satuan obat dari database
            self.combo_jenis.set(obat.satuan)

            if self.tree_resep.exists(item_id):
                data_lama = self.tree_resep.item(item_id, "values")
                jumlah_total = int(data_lama[1]) + jumlah_baru
                self.tree_resep.item(
                    item_id,
                    values=(obat.nama_obat, jumlah_total, obat.satuan, obat.dosis)
                )
            else:
                self.tree_resep.insert(
                    "",
                    tk.END,
                    iid=item_id,
                    values=(obat.nama_obat, jumlah_baru, obat.satuan, obat.dosis)
                )