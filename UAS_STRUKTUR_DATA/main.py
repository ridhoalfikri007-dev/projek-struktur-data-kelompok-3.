from penyimpanan import muat_data, simpan_data
from struktur_data.array_list import ArrayListPaket
from struktur_data.bst import BST
from struktur_data.hash_table import HashTablePelanggan
from struktur_data.graph import GraphDistribusi
from struktur_data.linked_list import LinkedListRiwayat
from struktur_data.stack import StackStatus
from struktur_data.antrean import QueuePengiriman


def ambil_semua_riwayat(linked_list):
    hasil = []
    current = linked_list.head

    while current is not None:
        hasil.append(current.data)
        current = current.next

    return hasil


def ambil_semua_antrean(queue):
    return queue.data.copy()


def main():
    daftar_paket = ArrayListPaket()
    pohon_paket = BST()
    data_pelanggan = HashTablePelanggan()
    jaringan_distribusi = GraphDistribusi()
    riwayat_paket = LinkedListRiwayat()
    riwayat_status = StackStatus()
    antrean_pengiriman = QueuePengiriman()

    data_tersimpan = muat_data()

    for paket in data_tersimpan.get("paket", []):
        indeks = len(daftar_paket)
        daftar_paket.sisip(indeks, paket)
        pohon_paket.insert(paket["id"], paket)

    for pelanggan in data_tersimpan.get("pelanggan", []):
        data_pelanggan.insert(
            pelanggan["id"],
            pelanggan["nama"],
            pelanggan["kontak"]
        )

    for riwayat in data_tersimpan.get("riwayat", []):
        riwayat_paket.tambah(riwayat)

    for paket in data_tersimpan.get("antrean", []):
        antrean_pengiriman.enqueue(paket)

    for wilayah, tetangga in data_tersimpan.get("graph", {}).items():
        jaringan_distribusi.tambah_wilayah(wilayah)

        for tujuan in tetangga:
            jaringan_distribusi.tambah_jalur(wilayah, tujuan)

    for riwayat in data_tersimpan.get("stack", []):
        riwayat_status.push(riwayat)

    print("Data sebelumnya berhasil dimuat.")

    while True:
        print("\n==========================================")
        print(" SISTEM MANAJEMEN DISTRIBUSI BARANG ")
        print("==========================================")
        print("1. Manajemen Data Paket")
        print("2. Manajemen Data Pelanggan")
        print("3. Pencarian Paket")
        print("4. Riwayat Paket")
        print("5. Antrean Pengiriman")
        print("6. Jaringan Distribusi")
        print("7. Riwayat Status")
        print("0. Keluar")
        print("==========================================")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            while True:
                print("\n=== MANAJEMEN DATA PAKET ===")
                print("1. Tambah Paket")
                print("2. Tampilkan Paket")
                print("0. Kembali")

                sub_pilihan = input("Pilih menu: ").strip()

                if sub_pilihan == "1":
                    print("\n=== TAMBAH PAKET ===")

                    id_paket = input("Masukkan ID Paket: ").strip()
                    barang = input("Masukkan Nama Barang: ").strip()
                    berat = input("Masukkan Berat (kg): ").strip()
                    tujuan = input("Masukkan Tujuan: ").strip()

                    if daftar_paket.cari_paket(id_paket) != -1:
                        print("ID paket sudah ada.")
                    else:
                        daftar_paket.tambah_paket(
                            id_paket, barang, berat, tujuan
                        )

                        indeks = daftar_paket.cari_paket(id_paket)

                        if indeks != -1:
                            paket = daftar_paket.ambil(indeks)
                            pohon_paket.insert(id_paket, paket)

                            data_tersimpan["paket"] = [
                                daftar_paket.ambil(i)
                                for i in range(len(daftar_paket))
                            ]

                            simpan_data(data_tersimpan)
                            print("Data paket berhasil disimpan ke BST dan JSON.")

                elif sub_pilihan == "2":
                    daftar_paket.tampilkan_paket()

                elif sub_pilihan == "0":
                    break

                else:
                    print("Pilihan tidak valid.")

        elif pilihan == "2":
            while True:
                print("\n=== MANAJEMEN DATA PELANGGAN ===")
                print("1. Tambah Pelanggan")
                print("2. Cari Pelanggan")
                print("3. Hapus Pelanggan")
                print("4. Tampilkan Pelanggan")
                print("5. Informasi Hash Table")
                print("0. Kembali")

                sub_pilihan = input("Pilih menu: ").strip()

                if sub_pilihan == "1":
                    print("\n=== TAMBAH PELANGGAN ===")

                    id_pelanggan = input("ID Pelanggan: ").strip().upper()
                    nama = input("Nama Pelanggan: ").strip()
                    kontak = input("Nomor Kontak: ").strip()

                    berhasil = data_pelanggan.insert(
                        id_pelanggan, nama, kontak
                    )

                    if berhasil:
                        data_tersimpan["pelanggan"] = [
                            data for data in data_pelanggan.tabel
                            if data is not None
                            and data is not data_pelanggan.DELETED
                        ]

                        simpan_data(data_tersimpan)

                elif sub_pilihan == "2":
                    id_pelanggan = input(
                        "Masukkan ID Pelanggan: "
                    ).strip().upper()

                    hasil = data_pelanggan.search(id_pelanggan)

                    if hasil is not None:
                        print("\nPelanggan ditemukan!")
                        print("ID     :", hasil["id"])
                        print("Nama   :", hasil["nama"])
                        print("Kontak :", hasil["kontak"])
                    else:
                        print("Pelanggan tidak ditemukan.")

                elif sub_pilihan == "3":
                    id_pelanggan = input(
                        "ID Pelanggan yang dihapus: "
                    ).strip().upper()

                    berhasil = data_pelanggan.delete(id_pelanggan)

                    if berhasil:
                        data_tersimpan["pelanggan"] = [
                            data for data in data_pelanggan.tabel
                            if data is not None
                            and data is not data_pelanggan.DELETED
                        ]

                        simpan_data(data_tersimpan)

                elif sub_pilihan == "4":
                    data_pelanggan.tampilkan()

                elif sub_pilihan == "5":
                    data_pelanggan.tampilkan_info()

                elif sub_pilihan == "0":
                    break

                else:
                    print("Pilihan tidak valid.")

        elif pilihan == "3":
            print("\n=== PENCARIAN PAKET (BST) ===")

            id_paket = input("Masukkan ID Paket: ").strip()
            hasil = pohon_paket.search(id_paket)

            if hasil is not None:
                print("\nPaket ditemukan!")
                print("ID Paket :", hasil["id"])
                print("Barang   :", hasil["barang"])
                print("Berat    :", hasil["berat"], "kg")
                print("Tujuan   :", hasil["tujuan"])
                print("Status   :", hasil["status"])
                print("Langkah pencarian:", pohon_paket.langkah_terakhir)
            else:
                print("Paket tidak ditemukan.")

        elif pilihan == "4":
            while True:
                print("\n=== RIWAYAT PAKET ===")
                print("1. Tambah Riwayat")
                print("2. Tampilkan Riwayat")
                print("3. Cari Riwayat")
                print("4. Hapus Riwayat")
                print("0. Kembali")

                sub_pilihan = input("Pilih menu: ").strip()

                if sub_pilihan == "1":
                    isi_riwayat = input("Masukkan riwayat paket: ").strip()

                    if isi_riwayat:
                        riwayat_paket.tambah(isi_riwayat)

                        data_tersimpan["riwayat"] = (
                            ambil_semua_riwayat(riwayat_paket)
                        )

                        simpan_data(data_tersimpan)

                elif sub_pilihan == "2":
                    riwayat_paket.tampilkan()

                elif sub_pilihan == "3":
                    target = input("Riwayat yang dicari: ")
                    riwayat_paket.cari(target)

                elif sub_pilihan == "4":
                    target = input("Riwayat yang dihapus: ")

                    sebelum = ambil_semua_riwayat(riwayat_paket)
                    riwayat_paket.hapus(target)
                    sesudah = ambil_semua_riwayat(riwayat_paket)

                    if len(sesudah) < len(sebelum):
                        data_tersimpan["riwayat"] = sesudah
                        simpan_data(data_tersimpan)

                elif sub_pilihan == "0":
                    break

                else:
                    print("Pilihan tidak valid.")

        elif pilihan == "5":
            while True:
                print("\n=== ANTREAN PENGIRIMAN (QUEUE) ===")
                print("1. Tambah Paket ke Antrean")
                print("2. Proses Paket")
                print("3. Lihat Paket Paling Depan")
                print("4. Lihat Paket Paling Belakang")
                print("5. Tampilkan Antrean")
                print("0. Kembali")

                sub_pilihan = input("Pilih menu: ").strip()

                if sub_pilihan == "1":
                    id_paket = input("Masukkan ID Paket: ").strip()

                    indeks = daftar_paket.cari_paket(id_paket)

                    if indeks != -1:
                        antrean_pengiriman.enqueue(id_paket)

                        data_tersimpan["antrean"] = (
                            ambil_semua_antrean(antrean_pengiriman)
                        )

                        simpan_data(data_tersimpan)
                    else:
                        print("ID Paket tidak ditemukan.")

                elif sub_pilihan == "2":
                    paket = antrean_pengiriman.dequeue()

                    if paket is not None:
                        data_tersimpan["antrean"] = (
                            ambil_semua_antrean(antrean_pengiriman)
                        )

                        simpan_data(data_tersimpan)

                elif sub_pilihan == "3":
                    antrean_pengiriman.front()

                elif sub_pilihan == "4":
                    antrean_pengiriman.rear()

                elif sub_pilihan == "5":
                    antrean_pengiriman.tampilkan()

                elif sub_pilihan == "0":
                    break

                else:
                    print("Pilihan tidak valid.")

        elif pilihan == "6":
            while True:
                print("\n=== JARINGAN DISTRIBUSI (GRAPH) ===")
                print("1. Tambah Wilayah")
                print("2. Tambah Jalur")
                print("3. Tampilkan Jaringan")
                print("4. Telusuri Wilayah (BFS)")
                print("5. Telusuri Wilayah (DFS)")
                print("0. Kembali")

                sub_pilihan = input("Pilih menu: ").strip()

                if sub_pilihan == "1":
                    wilayah = input("Masukkan nama wilayah: ").strip()

                    if wilayah:
                        jaringan_distribusi.tambah_wilayah(wilayah)

                        data_tersimpan["graph"] = (
                            jaringan_distribusi.adjacency_list.copy()
                        )

                        simpan_data(data_tersimpan)

                elif sub_pilihan == "2":
                    wilayah1 = input("Masukkan wilayah asal: ").strip()
                    wilayah2 = input("Masukkan wilayah tujuan: ").strip()

                    if wilayah1 and wilayah2:
                        jaringan_distribusi.tambah_jalur(
                            wilayah1, wilayah2
                        )

                        data_tersimpan["graph"] = (
                            jaringan_distribusi.adjacency_list.copy()
                        )

                        simpan_data(data_tersimpan)

                elif sub_pilihan == "3":
                    jaringan_distribusi.tampilkan_graph()

                elif sub_pilihan == "4":
                    mulai = input(
                        "Mulai penelusuran dari wilayah: "
                    ).strip()

                    hasil = jaringan_distribusi.bfs(mulai)

                    if hasil:
                        print("Hasil BFS:", hasil)
                    else:
                        print("Wilayah tidak ditemukan.")

                elif sub_pilihan == "5":
                    mulai = input(
                        "Mulai penelusuran dari wilayah: "
                    ).strip()

                    hasil = jaringan_distribusi.dfs(mulai)

                    if hasil:
                        print("Hasil DFS:", hasil)
                    else:
                        print("Wilayah tidak ditemukan.")

                elif sub_pilihan == "0":
                    break

                else:
                    print("Pilihan tidak valid.")

        elif pilihan == "7":
            while True:
                print("\n=== RIWAYAT STATUS (STACK) ===")
                print("1. Ubah Status Paket")
                print("2. Undo Perubahan Status")
                print("3. Lihat Status Terakhir")
                print("4. Tampilkan Riwayat Status")
                print("0. Kembali")

                sub_pilihan = input("Pilih menu: ").strip()

                if sub_pilihan == "1":
                    id_paket = input("Masukkan ID Paket: ").strip()
                    indeks = daftar_paket.cari_paket(id_paket)

                    if indeks == -1:
                        print("Paket tidak ditemukan.")
                        continue

                    paket = daftar_paket.ambil(indeks)
                    status_lama = paket["status"]

                    print("Status sekarang:", status_lama)
                    status_baru = input("Masukkan status baru: ").strip()

                    if not status_baru:
                        print("Status baru tidak boleh kosong.")
                        continue

                    if status_baru == status_lama:
                        print("Status tidak mengalami perubahan.")
                        continue

                    catatan = {
                        "id_paket": id_paket,
                        "status_lama": status_lama,
                        "status_baru": status_baru
                    }

                    riwayat_status.push(catatan)
                    paket["status"] = status_baru

                    data_tersimpan["paket"] = [
                        daftar_paket.ambil(i)
                        for i in range(len(daftar_paket))
                    ]

                    data_tersimpan["stack"] = riwayat_status.data.copy()
                    simpan_data(data_tersimpan)
                    print("Status paket berhasil diperbarui.")

                elif sub_pilihan == "2":
                    catatan = riwayat_status.pop()

                    if catatan is not None:
                        indeks = daftar_paket.cari_paket(
                            catatan["id_paket"]
                        )

                        if indeks != -1:
                            paket = daftar_paket.ambil(indeks)
                            paket["status"] = catatan["status_lama"]

                            data_tersimpan["paket"] = [
                                daftar_paket.ambil(i)
                                for i in range(len(daftar_paket))
                            ]

                            data_tersimpan["stack"] = (
                                riwayat_status.data.copy()
                            )

                            simpan_data(data_tersimpan)

                            print("Undo berhasil!")
                            print("ID Paket:", catatan["id_paket"])
                            print("Status kembali:", catatan["status_lama"])
                        else:
                            print("Paket tidak ditemukan.")

                elif sub_pilihan == "3":
                    riwayat_status.peek()

                elif sub_pilihan == "4":
                    riwayat_status.tampilkan()

                elif sub_pilihan == "0":
                    print("Kembali ke menu utama.")
                    break

                else:
                    print("Pilihan tidak valid.")

        elif pilihan == "0":
            print("Terima kasih telah menggunakan aplikasi.")
            break


if __name__ == "__main__":
    main()
