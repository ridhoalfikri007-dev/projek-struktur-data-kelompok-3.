
class ArrayListPaket:
    def __init__(self, kapasitas_awal=4):
        self.kapasitas = kapasitas_awal
        self.data = [None] * self.kapasitas
        self.ukuran = 0

    def __len__(self):
        return self.ukuran

    def _perbesar(self):
        kapasitas_baru = self.kapasitas * 2
        data_baru = [None] * kapasitas_baru

        for i in range(self.ukuran):
            data_baru[i] = self.data[i]

        self.data = data_baru
        self.kapasitas = kapasitas_baru

    def _cek_indeks(self, indeks):
        if indeks < 0 or indeks >= self.ukuran:
            raise IndexError("Indeks di luar jangkauan")

    def tambah_paket(self, id_paket, barang, berat, tujuan):
        if self.cari_paket(id_paket) != -1:
            print("ID paket sudah ada.")
            return
        paket = {
            "id": id_paket,
            "barang": barang,
            "berat": berat,
            "tujuan": tujuan,
            "status": "Menunggu"
        }

        if self.ukuran == self.kapasitas:
            self._perbesar()

        self.data[self.ukuran] = paket
        self.ukuran += 1

        print("Paket berhasil ditambahkan.")

    def ambil(self, indeks):
        self._cek_indeks(indeks)
        return self.data[indeks]

    def ubah(self, indeks, paket_baru):
        self._cek_indeks(indeks)
        self.data[indeks] = paket_baru

    def sisip(self, indeks, paket):
        if indeks < 0 or indeks > self.ukuran:
            raise IndexError("Indeks di luar jangkauan")

        if self.ukuran == self.kapasitas:
            self._perbesar()

        for j in range(self.ukuran, indeks, -1):
            self.data[j] = self.data[j - 1]

        self.data[indeks] = paket
        self.ukuran += 1

    def cari_paket(self, id_paket):
        for i in range(self.ukuran):
            if self.data[i]["id"] == id_paket:
                return i

        return -1

    def ubah_status(self, id_paket, status_baru):
        indeks = self.cari_paket(id_paket)

        if indeks == -1:
            print("Paket tidak ditemukan.")
            return

        self.data[indeks]["status"] = status_baru
        print("Status paket berhasil diperbarui.")

    def hapus(self, indeks):
        self._cek_indeks(indeks)

        paket = self.data[indeks]

        for j in range(indeks, self.ukuran - 1):
            self.data[j] = self.data[j + 1]

        self.ukuran -= 1
        self.data[self.ukuran] = None

        return paket

    def hapus_paket(self, id_paket):
        indeks = self.cari_paket(id_paket)

        if indeks == -1:
            print("Paket tidak ditemukan.")
            return

        self.hapus(indeks)
        print("Paket berhasil dihapus.")

    def tampilkan_paket(self):
        if self.ukuran == 0:
            print("Data paket masih kosong.")
            return

        print("\n=== DAFTAR PAKET ===")

        for i in range(self.ukuran):
            paket = self.data[i]

            print(f"\nIndeks  : {i}")
            print(f"ID Paket: {paket['id']}")
            print(f"Barang  : {paket['barang']}")
            print(f"Berat   : {paket['berat']} kg")
            print(f"Tujuan  : {paket['tujuan']}")
            print(f"Status  : {paket['status']}")

    def tampilkan_info(self):
        print("\n=== INFORMASI ARRAY LIST ===")
        print("Jumlah data :", self.ukuran)
        print("Kapasitas   :", self.kapasitas)

def main():
    daftar = ArrayListPaket()

    while True:
        print("\n================================")
        print("       ARRAY/LIST PAKET")
        print("================================")
        print("1. Tambah paket")
        print("2. Tampilkan paket")
        print("3. Cari paket")
        print("4. Ubah status paket")
        print("5. Hapus paket")
        print("6. Informasi kapasitas")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            id_paket = input("ID Paket: ").strip().upper()
            barang = input("Nama barang: ")
            try:
                berat = float(input("Berat (kg): "))
            except ValueError:
                print("Berat harus berupa angka.")
                continue
            tujuan = input("Tujuan: ")

            daftar.tambah_paket(
                id_paket, barang, berat, tujuan
            )

        elif pilihan == "2":
            daftar.tampilkan_paket()

        elif pilihan == "3":
            id_paket = input("Masukkan ID Paket: ").strip().upper()
            indeks = daftar.cari_paket(id_paket)

            if indeks != -1:
                print("\nPaket ditemukan:")
                print(daftar.ambil(indeks))
            else:
                print("Paket tidak ditemukan.")

        elif pilihan == "4":
            id_paket = input("ID Paket: ").strip().upper()
            status = input("Status baru: ")

            daftar.ubah_status(id_paket, status)

        elif pilihan == "5":
            id_paket = input("ID Paket yang dihapus: ").strip().upper()
            daftar.hapus_paket(id_paket)

        elif pilihan == "6":
            daftar.tampilkan_info()

        elif pilihan == "0":
            print("Program Array/List selesai.")
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
