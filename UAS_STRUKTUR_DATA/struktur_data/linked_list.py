class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListRiwayat:
    def __init__(self):
        self.head = None

    def tambah(self, data):
        node_baru = Node(data)

        if self.head is None:
            self.head = node_baru
        else:
            current = self.head

            while current.next is not None:
                current = current.next

            current.next = node_baru

        print("Riwayat berhasil ditambahkan.")

    def tampilkan(self):
        if self.head is None:
            print("Riwayat masih kosong.")
            return

        current = self.head
        nomor = 1

        print("\n=== RIWAYAT PAKET ===")

        while current is not None:
            print(f"{nomor}. {current.data}")
            current = current.next
            nomor += 1

    def cari(self, target):
        current = self.head
        nomor = 1

        while current is not None:
            if current.data == target:
                print(f"Riwayat ditemukan pada urutan {nomor}.")
                return

            current = current.next
            nomor += 1

        print("Riwayat tidak ditemukan.")

    def hapus(self, target):
        if self.head is None:
            print("Riwayat kosong.")
            return

        if self.head.data == target:
            self.head = self.head.next
            print("Riwayat berhasil dihapus.")
            return

        current = self.head

        while current.next is not None and current.next.data != target:
            current = current.next

        if current.next is None:
            print("Riwayat tidak ditemukan.")
        else:
            current.next = current.next.next
            print("Riwayat berhasil dihapus.")


def main():
    riwayat = LinkedListRiwayat()

    while True:
        print("\n=== MENU LINKED LIST ===")
        print("1. Tambah riwayat")
        print("2. Tampilkan riwayat")
        print("3. Cari riwayat")
        print("4. Hapus riwayat")
        print("5. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            data = input("Masukkan riwayat status paket: ")
            riwayat.tambah(data)

        elif pilihan == "2":
            riwayat.tampilkan()

        elif pilihan == "3":
            target = input("Riwayat yang dicari: ")
            riwayat.cari(target)

        elif pilihan == "4":
            target = input("Riwayat yang dihapus: ")
            riwayat.hapus(target)

        elif pilihan == "5":
            print("Program Linked List selesai.")
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
