class Paket:
    def __init__(self, id_paket, deskripsi, berat, tujuan, status="Diterima"):
        self.id_paket = id_paket
        self.deskripsi = deskripsi
        self.berat = berat
        self.tujuan = tujuan
        self.status = status

    def __str__(self):
        return f"{self.id_paket} | {self.deskripsi} | {self.berat} kg | {self.tujuan} | {self.status}"