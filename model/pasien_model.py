class ModelPasien:
    def __init__(self, nama, jenis_kelamin, tanggal_lahir, no_telepon, alamat, id_pasien=None, no_rm=None):
        self.id_pasien = id_pasien
        self.no_rm = no_rm
        self.nama = nama
        self.jenis_kelamin = jenis_kelamin
        self.tanggal_lahir = tanggal_lahir
        self.no_telepon = no_telepon
        self.alamat = alamat