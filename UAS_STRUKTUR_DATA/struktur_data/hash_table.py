class HashTablePelanggan:
    DELETED = object()

    def __init__(self, kapasitas_awal=8):
        self.kapasitas = kapasitas_awal
        self.tabel = [None] * self.kapasitas
        self.ukuran = 0
        self.total_collision = 0

    def _hash(self, id_pelanggan):
        nilai_hash = 0

        for karakter in id_pelanggan:
            nilai_hash += ord(karakter)

        return nilai_hash % self.kapasitas

    def _resize(self):
        data_lama = self.tabel

        self.kapasitas *= 2
        self.tabel = [None] * self.kapasitas
        self.ukuran = 0

        for item in data_lama:
            if item is not None and item is not self.DELETED:
                self._insert_ulang(item)

    def _insert_ulang(self, pelanggan):
        indeks = self._hash(pelanggan["id"])

        while self.tabel[indeks] is not None:
            indeks = (indeks + 1) % self.kapasitas

        self.tabel[indeks] = pelanggan
        self.ukuran += 1

    def insert(self, id_pelanggan, nama, kontak):
        if self.search(id_pelanggan) is not None:
            print("ID pelanggan sudah terdaftar.")
            return False

        if (self.ukuran + 1) / self.kapasitas > 0.7:
            self._resize()

        pelanggan = {
            "id": id_pelanggan,
            "nama": nama,
            "kontak": kontak
        }

        indeks = self._hash(id_pelanggan)
        jumlah_collision = 0

        while self.tabel[indeks] is not None:
            if self.tabel[indeks] is self.DELETED:
                break

            jumlah_collision += 1
            indeks = (indeks + 1) % self.kapasitas

        self.total_collision += jumlah_collision
        self.tabel[indeks] = pelanggan
        self.ukuran += 1

        print("Pelanggan berhasil ditambahkan.")
        if jumlah_collision > 0:
            print("Collision terjadi:", jumlah_collision)

        return True

    def search(self, id_pelanggan):
        indeks = self._hash(id_pelanggan)

        for _ in range(self.kapasitas):
            data = self.tabel[indeks]

            if data is None:
                return None

            if data is not self.DELETED:
                if data["id"] == id_pelanggan:
                    return data

            indeks = (indeks + 1) % self.kapasitas

        return None

    def delete(self, id_pelanggan):
        indeks = self._hash(id_pelanggan)

        for _ in range(self.kapasitas):
            data = self.tabel[indeks]

            if data is None:
                print("Pelanggan tidak ditemukan.")
                return False

            if data is not self.DELETED:
                if data["id"] == id_pelanggan:
                    self.tabel[indeks] = self.DELETED
                    self.ukuran -= 1
                    print("Pelanggan berhasil dihapus.")
                    return True

            indeks = (indeks + 1) % self.kapasitas

        print("Pelanggan tidak ditemukan.")
        return False

    def tampilkan(self):
        print("\n=== DATA HASH TABLE ===")

        if self.ukuran == 0:
            print("Data pelanggan masih kosong.")
            return

        for indeks, data in enumerate(self.tabel):
            if data is None:
                continue

            if data is self.DELETED:
                continue

            print(
                f"Indeks {indeks}: "
                f"{data['id']} | {data['nama']} | {data['kontak']}"
            )

    def tampilkan_info(self):
        load_factor = self.ukuran / self.kapasitas

        print("\n=== INFORMASI HASH TABLE ===")
        print("Jumlah data       :", self.ukuran)
        print("Kapasitas tabel   :", self.kapasitas)
        print("Load factor       :", round(load_factor, 2))
        print("Total collision   :", self.total_collision)


def main():
    tabel = HashTablePelanggan()

    while True:
        print("\n==============================")
        print("       HASH TABLE PELANGGAN")
        print("==============================")
        print("1. Tambah pelanggan")
        print("2. Cari pelanggan")
        print("3. Hapus pelanggan")
        print("4. Tampilkan pelanggan")
        print("5. Informasi Hash Table")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            id_pelanggan = input("ID Pelanggan: ").strip().upper()
            nama = input("Nama: ")
            kontak = input("Nomor kontak: ")

            tabel.insert(id_pelanggan, nama, kontak)

        elif pilihan == "2":
            id_pelanggan = input("Masukkan ID Pelanggan: ").strip().upper()
            hasil = tabel.search(id_pelanggan)

            if hasil is not None:
                print("\nPelanggan ditemukan:")
                print(hasil)
            else:
                print("Pelanggan tidak ditemukan.")

        elif pilihan == "3":
            id_pelanggan = input("ID Pelanggan yang dihapus: ").strip().upper()
            tabel.delete(id_pelanggan)

        elif pilihan == "4":
            tabel.tampilkan()

        elif pilihan == "5":
            tabel.tampilkan_info()

        elif pilihan == "0":
            print("Program Hash Table selesai.")
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
