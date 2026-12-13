class StackStatus:
    def __init__(self):
        self.data = []

    def push(self, status):
        self.data.append(status)
        print("Riwayat perubahan status berhasil disimpan.")

    def pop(self):
        if self.is_empty():
            print("Stack kosong.")
            return None

        status = self.data.pop()
        print("Perubahan status terakhir berhasil dibatalkan.")
        return status

    def peek(self):
        if self.is_empty():
            print("Stack kosong.")
        else:
            print("Status paling atas:", self.data[-1])

    def is_empty(self):
        return len(self.data) == 0

    def tampilkan(self):
        if self.is_empty():
            print("Stack kosong.")
            return

        print("\n=== RIWAYAT STATUS (STACK) ===")

        for i in range(len(self.data) - 1, -1, -1):
            riwayat = self.data[i]

            if isinstance(riwayat, dict):
                print(
                    f"{i + 1}. Paket {riwayat['id_paket']}: "
                    f"{riwayat['status_lama']} -> "
                    f"{riwayat['status_baru']}"
                )
            else:
                print(f"{i + 1}. {riwayat}")

        print("TOP berada pada data paling atas.")


def main():
    stack = StackStatus()

    while True:
        print("\n=== MENU STACK ===")
        print("1. Push status")
        print("2. Pop status (Undo)")
        print("3. Peek status")
        print("4. Tampilkan Stack")
        print("5. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            status = input("Masukkan status paket: ")
            stack.push(status)

        elif pilihan == "2":
            stack.pop()

        elif pilihan == "3":
            stack.peek()

        elif pilihan == "4":
            stack.tampilkan()

        elif pilihan == "5":
            print("Program Stack selesai.")
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
