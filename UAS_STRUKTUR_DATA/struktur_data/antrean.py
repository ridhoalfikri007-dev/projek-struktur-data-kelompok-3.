class QueuePengiriman:
    def __init__(self):
        self.data = []

    def enqueue(self, paket):
        self.data.append(paket)
        print(f"Paket {paket} masuk antrean.")

    def dequeue(self):
        if self.is_empty():
            print("Queue kosong.")
            return None

        paket = self.data.pop(0)
        print(f"Paket {paket} diproses untuk pengiriman.")
        return paket

    def front(self):
        if self.is_empty():
            print("Queue kosong.")
        else:
            print("Paket paling depan:", self.data[0])

    def rear(self):
        if self.is_empty():
            print("Queue kosong.")
        else:
            print("Paket paling belakang:", self.data[-1])

    def is_empty(self):
        return len(self.data) == 0

    def tampilkan(self):
        if self.is_empty():
            print("Queue kosong.")
            return

        print("\n=== ANTREAN PENGIRIMAN ===")
        print("Front ->", self.data, "<- Rear")


def main():
    queue = QueuePengiriman()

    while True:
        print("\n=== MENU QUEUE ===")
        print("1. Enqueue paket")
        print("2. Dequeue paket")
        print("3. Lihat paket paling depan")
        print("4. Lihat paket paling belakang")
        print("5. Tampilkan antrean")
        print("6. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            paket = input("Masukkan ID Paket: ")
            queue.enqueue(paket)

        elif pilihan == "2":
            queue.dequeue()

        elif pilihan == "3":
            queue.front()

        elif pilihan == "4":
            queue.rear()

        elif pilihan == "5":
            queue.tampilkan()

        elif pilihan == "6":
            print("Program Queue selesai.")
            break

        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    main()
