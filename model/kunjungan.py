class ModelKunjungan:
    def __init__(self, id_pasien, id_dokter, diagnosis, keluhan, id_kunjungan=None, tanggal_kunjungan=None):
        self.id_kunjungan = id_kunjungan
        self.id_pasien = id_pasien
        self.id_dokter = id_dokter
        self.tanggal_kunjungan = tanggal_kunjungan
        self.diagnosis = diagnosis
        self.keluhan = keluhan