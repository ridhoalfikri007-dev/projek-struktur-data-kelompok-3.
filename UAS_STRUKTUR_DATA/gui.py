import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

from penyimpanan import muat_data, simpan_data
from struktur_data.array_list import ArrayListPaket
from struktur_data.bst import BST
from struktur_data.hash_table import HashTablePelanggan
from struktur_data.graph import GraphDistribusi
from struktur_data.linked_list import LinkedListRiwayat
from struktur_data.stack import StackStatus
from struktur_data.antrean import QueuePengiriman

DEEP_BLUE = "#163C54"
OCEAN_BLUE = "#204D68"
STEEL_BLUE = "#426A83"
LIGHT_GRAY = "#E5E5E5"
WHITE = "#FFFFFF"
DARK_TEXT = "#263746"
MUTED_TEXT = "#71808C"
BACKGROUND = "#F4F6F8"
DANGER = "#A94D4D"


class LogiManage:
    def __init__(self, root):
        self.root = root
        self.root.title(
            "LogiManage | Sistem Manajemen Distribusi dan Pengiriman Barang"
        )
        self.root.geometry("1200x750")
        self.root.minsize(980, 620)
        self.root.configure(bg=BACKGROUND)

        self.data = muat_data()
        default_data = {
            "paket": [],
            "pelanggan": [],
            "riwayat": [],
            "antrean": [],
            "graph": {},
            "stack": []
        }
        for key, value in default_data.items():
            self.data.setdefault(key, value)

        self.daftar_paket = ArrayListPaket()
        for paket in self.data["paket"]:
            self.daftar_paket.sisip(len(self.daftar_paket), paket)

        self.data_pelanggan = HashTablePelanggan()
        for pelanggan in self.data["pelanggan"]:
            self.data_pelanggan.insert(
                pelanggan["id"], pelanggan["nama"], pelanggan["kontak"]
            )

        self.riwayat_paket = LinkedListRiwayat()
        for item in self.data["riwayat"]:
            self.riwayat_paket.tambah(item)

        self.antrean_pengiriman = QueuePengiriman()
        self.antrean_pengiriman.data = list(self.data["antrean"])

        self.jaringan = GraphDistribusi()
        self.jaringan.adjacency_list = {
            wilayah: list(tetangga)
            for wilayah, tetangga in self.data["graph"].items()
        }

        self.riwayat_status = StackStatus()
        self.riwayat_status.data = list(self.data["stack"])

        self.bangun_bst()
        self.menu_buttons = {}
        self.current_page = "Dashboard"

        self.buat_tampilan()
        self.tampilkan_dashboard()

    def bangun_bst(self):
        self.pohon_paket = BST()
        for i in range(len(self.daftar_paket)):
            paket = self.daftar_paket.ambil(i)
            self.pohon_paket.insert(paket["id"], paket)

    def ambil_semua_pelanggan(self):
        hasil = []
        for item in self.data_pelanggan.tabel:
            if item is not None and item is not self.data_pelanggan.DELETED:
                hasil.append(item)
        return hasil

    def ambil_semua_riwayat(self):
        hasil = []
        current = self.riwayat_paket.head
        while current is not None:
            hasil.append(current.data)
            current = current.next
        return hasil

    def simpan_semua(self):
        self.data["paket"] = [
            self.daftar_paket.ambil(i)
            for i in range(len(self.daftar_paket))
        ]
        self.data["pelanggan"] = self.ambil_semua_pelanggan()
        self.data["riwayat"] = self.ambil_semua_riwayat()
        self.data["antrean"] = list(self.antrean_pengiriman.data)
        self.data["graph"] = {
            wilayah: list(tetangga)
            for wilayah, tetangga in self.jaringan.adjacency_list.items()
        }
        self.data["stack"] = list(self.riwayat_status.data)
        simpan_data(self.data)
        self.bangun_bst()

    def catat_riwayat(self, teks):
        self.riwayat_paket.tambah(teks)
        self.simpan_semua()

    def ubah_status_paket(self, id_paket, status_baru):
        indeks = self.daftar_paket.cari_paket(id_paket)
        if indeks == -1:
            return False

        paket = self.daftar_paket.ambil(indeks)
        status_lama = paket["status"]
        if status_lama == status_baru:
            return False

        self.riwayat_status.push({
            "id_paket": id_paket,
            "status_lama": status_lama,
            "status_baru": status_baru
        })
        paket_baru = dict(paket)
        paket_baru["status"] = status_baru
        self.daftar_paket.ubah(indeks, paket_baru)

        self.riwayat_paket.tambah(
            f"{id_paket}: status {status_lama} menjadi {status_baru}"
        )
        self.simpan_semua()
        return True

    def buat_tampilan(self):
        self.sidebar = tk.Frame(self.root, bg=DEEP_BLUE, width=240)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        logo = tk.Frame(self.sidebar, bg=DEEP_BLUE)
        logo.pack(fill="x", padx=22, pady=(30, 35))

        tk.Label(
            logo, text="LogiManage",
            font=("Segoe UI", 22, "bold"),
            bg=DEEP_BLUE, fg=WHITE
        ).pack(anchor="w")

        tk.Label(
            logo, text="LOGISTICS MANAGEMENT SYSTEM",
            font=("Segoe UI", 7, "bold"),
            bg=DEEP_BLUE, fg="#B9CCD8"
        ).pack(anchor="w", pady=(5, 0))

        tk.Label(
            self.sidebar, text="MENU UTAMA",
            font=("Segoe UI", 9, "bold"),
            bg=DEEP_BLUE, fg="#A9BDCA"
        ).pack(anchor="w", padx=24, pady=(0, 12))

        menus = [
            ("Dashboard", "⌂"),
            ("Data Paket", "▣"),
            ("Data Pelanggan", "♙"),
            ("Pencarian Paket", "⌕"),
            ("Riwayat Paket", "◷"),
            ("Antrean Pengiriman", "☷"),
            ("Jaringan Distribusi", "⌘"),
            ("Riwayat Status", "↶")
        ]
        for nama, ikon in menus:
            btn = tk.Button(
                self.sidebar,
                text=f"   {ikon}     {nama}",
                font=("Segoe UI", 10),
                bg=DEEP_BLUE, fg="#DCE7ED",
                activebackground=OCEAN_BLUE,
                activeforeground=WHITE,
                anchor="w", relief="flat", bd=0,
                padx=15, pady=12, cursor="hand2",
                command=lambda n=nama: self.pilih_menu(n)
            )
            btn.pack(fill="x", padx=12, pady=2)
            self.menu_buttons[nama] = btn

        tk.Frame(self.sidebar, bg="#34576D", height=1).pack(
            fill="x", padx=20, pady=(25, 15)
        )
        tk.Label(
            self.sidebar, text="SISTEM MANAJEMEN LOGISTIK",
            font=("Segoe UI", 8), bg=DEEP_BLUE, fg="#A9BDCA"
        ).pack(anchor="w", padx=22)
        tk.Label(
            self.sidebar, text="Versi 1.0",
            font=("Segoe UI", 8), bg=DEEP_BLUE, fg="#A9BDCA"
        ).pack(anchor="w", padx=22, pady=(5, 20))

        self.main_area = tk.Frame(self.root, bg=BACKGROUND)
        self.main_area.pack(side="right", fill="both", expand=True)

        self.header = tk.Frame(self.main_area, bg=WHITE, height=75)
        self.header.pack(fill="x")
        self.header.pack_propagate(False)

        self.header_title = tk.Label(
            self.header, text="Dashboard",
            font=("Segoe UI", 18, "bold"),
            bg=WHITE, fg=DARK_TEXT
        )
        self.header_title.pack(side="left", padx=30)

        tk.Label(
            self.header, text="LogiManage",
            font=("Segoe UI", 10, "bold"),
            bg=WHITE, fg=OCEAN_BLUE
        ).pack(side="right", padx=30)

        tk.Frame(self.main_area, bg=LIGHT_GRAY, height=1).pack(fill="x")
        self.content = tk.Frame(self.main_area, bg=BACKGROUND)
        self.content.pack(fill="both", expand=True, padx=30, pady=25)

        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Treeview", background=WHITE, foreground=DARK_TEXT,
            rowheight=32, fieldbackground=WHITE,
            font=("Segoe UI", 9)
        )
        style.configure(
            "Treeview.Heading", background=DEEP_BLUE,
            foreground=WHITE, font=("Segoe UI", 9, "bold"), padding=9
        )
        style.map(
            "Treeview",
            background=[("selected", STEEL_BLUE)],
            foreground=[("selected", WHITE)]
        )

    def bersihkan(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def pilih_menu(self, nama):
        self.current_page = nama
        for btn in self.menu_buttons.values():
            btn.configure(bg=DEEP_BLUE, fg="#DCE7ED")
        self.menu_buttons[nama].configure(bg=OCEAN_BLUE, fg=WHITE)

        halaman = {
            "Dashboard": self.tampilkan_dashboard,
            "Data Paket": self.tampilkan_data_paket,
            "Data Pelanggan": self.tampilkan_data_pelanggan,
            "Pencarian Paket": self.tampilkan_pencarian,
            "Riwayat Paket": self.tampilkan_riwayat,
            "Antrean Pengiriman": self.tampilkan_antrean,
            "Jaringan Distribusi": self.tampilkan_graph,
            "Riwayat Status": self.tampilkan_stack
        }
        halaman[nama]()

    def judul_halaman(self, judul, deskripsi):
        self.header_title.configure(text=judul)
        tk.Label(
            self.content, text=judul,
            font=("Segoe UI", 21, "bold"),
            bg=BACKGROUND, fg=DARK_TEXT
        ).pack(anchor="w")
        tk.Label(
            self.content, text=deskripsi,
            font=("Segoe UI", 10),
            bg=BACKGROUND, fg=MUTED_TEXT
        ).pack(anchor="w", pady=(5, 20))

    def tombol(self, parent, teks, perintah, warna=OCEAN_BLUE):
        return tk.Button(
            parent, text=teks, command=perintah,
            bg=warna, fg=WHITE, activebackground=STEEL_BLUE,
            activeforeground=WHITE, font=("Segoe UI", 9, "bold"),
            relief="flat", padx=14, pady=9, cursor="hand2"
        )

    def buat_tabel(self, parent, kolom, heading, widths=None):
        area = tk.Frame(parent, bg=WHITE)
        area.pack(fill="both", expand=True, padx=16, pady=(0, 16))
        tree = ttk.Treeview(area, columns=kolom, show="headings")
        for i, key in enumerate(kolom):
            tree.heading(key, text=heading[i])
            tree.column(
                key,
                width=(widths[i] if widths else 150),
                anchor="center" if i == 0 else "w"
            )
        scroll_y = ttk.Scrollbar(area, orient="vertical", command=tree.yview)
        scroll_x = ttk.Scrollbar(area, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        tree.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")
        area.rowconfigure(0, weight=1)
        area.columnconfigure(0, weight=1)
        return tree

    def panel_tabel(self, judul):
        panel = tk.Frame(
            self.content, bg=WHITE,
            highlightbackground=LIGHT_GRAY, highlightthickness=1
        )
        panel.pack(fill="both", expand=True)
        tk.Label(
            panel, text=judul, font=("Segoe UI", 13, "bold"),
            bg=WHITE, fg=DARK_TEXT
        ).pack(anchor="w", padx=18, pady=(16, 12))
        return panel

    def form_dialog(self, title, fields, initial=None):
        win = tk.Toplevel(self.root)
        win.title(title)
        win.geometry("430x{}".format(190 + len(fields) * 68))
        win.resizable(False, False)
        win.configure(bg=WHITE)
        win.transient(self.root)
        win.grab_set()

        tk.Label(
            win, text=title, font=("Segoe UI", 16, "bold"),
            bg=WHITE, fg=DEEP_BLUE
        ).pack(pady=(20, 12))

        body = tk.Frame(win, bg=WHITE)
        body.pack(fill="x", padx=30)
        variables = {}

        for key, label in fields:
            tk.Label(
                body, text=label, font=("Segoe UI", 9, "bold"),
                bg=WHITE, fg=DARK_TEXT
            ).pack(anchor="w", pady=(7, 3))
            var = tk.StringVar(value="" if initial is None else str(initial.get(key, "")))
            entry = tk.Entry(body, textvariable=var, font=("Segoe UI", 10), relief="solid", bd=1)
            entry.pack(fill="x", ipady=6)
            variables[key] = var

        result = {"values": None}

        def submit():
            values = {key: var.get().strip() for key, var in variables.items()}
            if any(not value for value in values.values()):
                messagebox.showwarning("Data belum lengkap", "Semua kolom wajib diisi.", parent=win)
                return
            result["values"] = values
            win.destroy()

        self.tombol(win, "SIMPAN", submit).pack(fill="x", padx=30, pady=18)
        self.root.wait_window(win)
        return result["values"]

    def tampilkan_dashboard(self):
        self.bersihkan()
        self.header_title.configure(text="Dashboard")
        tk.Label(
            self.content, text="Selamat Datang di LogiManage",
            font=("Segoe UI", 21, "bold"), bg=BACKGROUND, fg=DARK_TEXT
        ).pack(anchor="w")
        tk.Label(
            self.content,
            text="Sistem Manajemen Distribusi dan Pengiriman Barang",
            font=("Segoe UI", 10), bg=BACKGROUND, fg=MUTED_TEXT
        ).pack(anchor="w", pady=(5, 25))

        cards = [
            ("TOTAL PAKET", len(self.daftar_paket), "Data paket terdaftar"),
            ("PELANGGAN", self.data_pelanggan.ukuran, "Data pelanggan"),
            ("ANTREAN", len(self.antrean_pengiriman.data), "Paket menunggu pengiriman"),
            ("WILAYAH", len(self.jaringan.adjacency_list), "Wilayah distribusi")
        ]
        card_area = tk.Frame(self.content, bg=BACKGROUND)
        card_area.pack(fill="x")
        for title, number, caption in cards:
            card = tk.Frame(card_area, bg=WHITE, highlightbackground=LIGHT_GRAY, highlightthickness=1)
            card.pack(side="left", fill="both", expand=True, padx=(0, 12), ipady=15)
            tk.Label(card, text=title, font=("Segoe UI", 9, "bold"), bg=WHITE, fg=MUTED_TEXT).pack(anchor="w", padx=16, pady=(14, 4))
            tk.Label(card, text=str(number), font=("Segoe UI", 27, "bold"), bg=WHITE, fg=OCEAN_BLUE).pack(anchor="w", padx=16)
            tk.Label(card, text=caption, font=("Segoe UI", 8), bg=WHITE, fg=MUTED_TEXT).pack(anchor="w", padx=16, pady=(3, 10))

        panel = tk.Frame(self.content, bg=WHITE, highlightbackground=LIGHT_GRAY, highlightthickness=1)
        panel.pack(fill="both", expand=True, pady=(24, 0))
        tk.Label(panel, text="Tentang LogiManage", font=("Segoe UI", 14, "bold"), bg=WHITE, fg=DARK_TEXT).pack(anchor="w", padx=22, pady=(22, 12))
        tk.Label(
            panel,
            text=(
                "LogiManage membantu pengelolaan data paket, pelanggan, dan proses distribusi pengiriman barang.\n\n"
                "Aplikasi menerapkan tujuh struktur data: Array/List, Linked List, Stack, Queue, "
                "Binary Search Tree, Hash Table, dan Graph."
            ),
            font=("Segoe UI", 10), bg=WHITE, fg=MUTED_TEXT,
            justify="left", wraplength=780
        ).pack(anchor="w", padx=22, pady=(0, 20))
        tk.Label(panel, text="KELOMPOK 3 | STRUKTUR DATA", font=("Segoe UI", 9, "bold"), bg=WHITE, fg=STEEL_BLUE).pack(anchor="w", padx=22)

    def tampilkan_data_paket(self):
        self.bersihkan()
        self.judul_halaman("Manajemen Data Paket", "Tambah, lihat, ubah, dan hapus informasi paket.")
        bar = tk.Frame(self.content, bg=BACKGROUND)
        bar.pack(fill="x", pady=(0, 14))
        self.tombol(bar, "+ Tambah Paket", self.tambah_paket).pack(side="left", padx=(0, 8))
        self.tombol(bar, "Ubah Data", self.ubah_paket, STEEL_BLUE).pack(side="left", padx=8)
        self.tombol(bar, "Hapus Paket", self.hapus_paket, DANGER).pack(side="left", padx=8)
        self.tombol(bar, "Refresh", self.refresh_paket, DEEP_BLUE).pack(side="right")
        panel = self.panel_tabel("Daftar Paket")
        self.tabel_paket = self.buat_tabel(
            panel, ("id", "barang", "berat", "tujuan", "status"),
            ("ID PAKET", "NAMA BARANG", "BERAT (KG)", "TUJUAN", "STATUS"),
            (130, 190, 110, 180, 150)
        )
        self.refresh_paket()

    def refresh_paket(self):
        if not hasattr(self, "tabel_paket") or not self.tabel_paket.winfo_exists():
            return
        for row in self.tabel_paket.get_children():
            self.tabel_paket.delete(row)
        for i in range(len(self.daftar_paket)):
            p = self.daftar_paket.ambil(i)
            self.tabel_paket.insert("", "end", values=(p["id"], p["barang"], p["berat"], p["tujuan"], p["status"]))

    def tambah_paket(self):
        values = self.form_dialog("Tambah Paket", [
            ("id", "ID Paket"), ("barang", "Nama Barang"),
            ("berat", "Berat (kg)"), ("tujuan", "Tujuan")
        ])
        if not values:
            return
        id_paket = values["id"].upper()
        if self.daftar_paket.cari_paket(id_paket) != -1:
            messagebox.showerror("ID sudah ada", "ID paket sudah terdaftar.")
            return
        try:
            berat = float(values["berat"])
            if berat <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Berat tidak valid", "Berat harus angka lebih dari 0.")
            return
        self.daftar_paket.tambah_paket(id_paket, values["barang"], berat, values["tujuan"])
        self.catat_riwayat(f"Paket {id_paket} ditambahkan.")
        self.simpan_semua()
        self.refresh_paket()
        messagebox.showinfo("Berhasil", "Paket berhasil ditambahkan.")

    def paket_terpilih(self):
        selected = self.tabel_paket.selection()
        if not selected:
            messagebox.showwarning("Pilih data", "Pilih paket pada tabel terlebih dahulu.")
            return None
        return self.tabel_paket.item(selected[0], "values")[0]

    def ubah_paket(self):
        id_paket = self.paket_terpilih()
        if not id_paket:
            return
        idx = self.daftar_paket.cari_paket(id_paket)
        lama = self.daftar_paket.ambil(idx)
        values = self.form_dialog("Ubah Paket", [
            ("barang", "Nama Barang"), ("berat", "Berat (kg)"), ("tujuan", "Tujuan")
        ], lama)
        if not values:
            return
        try:
            berat = float(values["berat"])
            if berat <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Berat tidak valid", "Berat harus angka lebih dari 0.")
            return
        baru = dict(lama)
        baru.update({"barang": values["barang"], "berat": berat, "tujuan": values["tujuan"]})
        self.daftar_paket.ubah(idx, baru)
        self.catat_riwayat(f"Data paket {id_paket} diperbarui.")
        self.simpan_semua()
        self.refresh_paket()
        messagebox.showinfo("Berhasil", "Data paket berhasil diubah.")

    def hapus_paket(self):
        id_paket = self.paket_terpilih()
        if not id_paket:
            return
        if not messagebox.askyesno("Konfirmasi", f"Hapus paket {id_paket}?"):
            return
        self.daftar_paket.hapus_paket(id_paket)
        self.antrean_pengiriman.data = [x for x in self.antrean_pengiriman.data if x != id_paket]
        self.catat_riwayat(f"Paket {id_paket} dihapus.")
        self.simpan_semua()
        self.refresh_paket()
        messagebox.showinfo("Berhasil", "Paket berhasil dihapus.")

    def tampilkan_data_pelanggan(self):
        self.bersihkan()
        self.judul_halaman("Data Pelanggan", "Kelola data pelanggan menggunakan Hash Table.")
        bar = tk.Frame(self.content, bg=BACKGROUND)
        bar.pack(fill="x", pady=(0, 14))
        self.tombol(bar, "+ Tambah Pelanggan", self.tambah_pelanggan).pack(side="left", padx=(0, 8))
        self.tombol(bar, "Cari Pelanggan", self.cari_pelanggan, STEEL_BLUE).pack(side="left", padx=8)
        self.tombol(bar, "Hapus Pelanggan", self.hapus_pelanggan, DANGER).pack(side="left", padx=8)
        self.tombol(bar, "Refresh", self.refresh_pelanggan, DEEP_BLUE).pack(side="right")
        panel = self.panel_tabel("Daftar Pelanggan")
        self.tabel_pelanggan = self.buat_tabel(
            panel, ("id", "nama", "kontak"),
            ("ID PELANGGAN", "NAMA PELANGGAN", "NOMOR KONTAK"),
            (170, 280, 220)
        )
        self.refresh_pelanggan()

    def refresh_pelanggan(self):
        if not hasattr(self, "tabel_pelanggan") or not self.tabel_pelanggan.winfo_exists():
            return
        for row in self.tabel_pelanggan.get_children():
            self.tabel_pelanggan.delete(row)
        for p in self.ambil_semua_pelanggan():
            self.tabel_pelanggan.insert("", "end", values=(p["id"], p["nama"], p["kontak"]))

    def tambah_pelanggan(self):
        values = self.form_dialog("Tambah Pelanggan", [
            ("id", "ID Pelanggan"), ("nama", "Nama Pelanggan"), ("kontak", "Nomor Kontak")
        ])
        if not values:
            return
        id_p = values["id"].upper()
        if not self.data_pelanggan.insert(id_p, values["nama"], values["kontak"]):
            messagebox.showerror("Gagal", "ID pelanggan sudah terdaftar.")
            return
        self.simpan_semua()
        self.refresh_pelanggan()
        messagebox.showinfo("Berhasil", "Pelanggan berhasil ditambahkan.")

    def cari_pelanggan(self):
        id_p = simpledialog.askstring("Cari Pelanggan", "Masukkan ID pelanggan:", parent=self.root)
        if not id_p:
            return
        hasil = self.data_pelanggan.search(id_p.strip().upper())
        if hasil:
            messagebox.showinfo(
                "Pelanggan ditemukan",
                f"ID: {hasil['id']}\nNama: {hasil['nama']}\nKontak: {hasil['kontak']}"
            )
        else:
            messagebox.showwarning("Tidak ditemukan", "Data pelanggan tidak ditemukan.")

    def hapus_pelanggan(self):
        selected = self.tabel_pelanggan.selection()
        if not selected:
            messagebox.showwarning("Pilih data", "Pilih pelanggan pada tabel terlebih dahulu.")
            return
        id_p = self.tabel_pelanggan.item(selected[0], "values")[0]
        if messagebox.askyesno("Konfirmasi", f"Hapus pelanggan {id_p}?"):
            if self.data_pelanggan.delete(id_p):
                self.simpan_semua()
                self.refresh_pelanggan()
                messagebox.showinfo("Berhasil", "Pelanggan berhasil dihapus.")

    def tampilkan_pencarian(self):
        self.bersihkan()
        self.judul_halaman("Pencarian Paket", "Cari paket berdasarkan ID menggunakan Binary Search Tree.")
        panel = tk.Frame(self.content, bg=WHITE, highlightbackground=LIGHT_GRAY, highlightthickness=1)
        panel.pack(fill="x", pady=(5, 15))
        tk.Label(panel, text="Masukkan ID Paket", font=("Segoe UI", 10, "bold"), bg=WHITE, fg=DARK_TEXT).pack(anchor="w", padx=20, pady=(18, 6))
        row = tk.Frame(panel, bg=WHITE)
        row.pack(fill="x", padx=20, pady=(0, 20))
        self.entry_cari_bst = tk.Entry(row, font=("Segoe UI", 11), relief="solid", bd=1)
        self.entry_cari_bst.pack(side="left", fill="x", expand=True, ipady=8)
        self.tombol(row, "Cari Paket", self.proses_cari_bst).pack(side="left", padx=(10, 0))
        self.hasil_bst = tk.Label(
            self.content, text="Hasil pencarian akan ditampilkan di sini.",
            font=("Segoe UI", 11), bg=BACKGROUND, fg=MUTED_TEXT, justify="left"
        )
        self.hasil_bst.pack(anchor="w", pady=10)

    def proses_cari_bst(self):
        id_p = self.entry_cari_bst.get().strip().upper()
        if not id_p:
            messagebox.showwarning("Input kosong", "Masukkan ID paket.")
            return
        hasil = self.pohon_paket.search(id_p)
        if hasil is None:
            self.hasil_bst.configure(text=f"Paket {id_p} tidak ditemukan.", fg=DANGER)
        else:
            self.hasil_bst.configure(
                text=(
                    f"PAKET DITEMUKAN\n\nID Paket : {hasil['id']}\n"
                    f"Barang   : {hasil['barang']}\nBerat    : {hasil['berat']} kg\n"
                    f"Tujuan   : {hasil['tujuan']}\nStatus   : {hasil['status']}\n"
                    f"Langkah pencarian BST: {self.pohon_paket.langkah_terakhir}"
                ),
                fg=DARK_TEXT
            )

    def tampilkan_riwayat(self):
        self.bersihkan()
        self.judul_halaman("Riwayat Paket", "Lihat dan kelola catatan riwayat menggunakan Linked List.")
        bar = tk.Frame(self.content, bg=BACKGROUND)
        bar.pack(fill="x", pady=(0, 14))
        self.tombol(bar, "+ Tambah Catatan", self.tambah_riwayat).pack(side="left", padx=(0, 8))
        self.tombol(bar, "Cari Catatan", self.cari_riwayat, STEEL_BLUE).pack(side="left", padx=8)
        self.tombol(bar, "Hapus Catatan", self.hapus_riwayat, DANGER).pack(side="left", padx=8)
        panel = self.panel_tabel("Daftar Riwayat")
        self.tabel_riwayat = self.buat_tabel(panel, ("nomor", "catatan"), ("NO.", "CATATAN RIWAYAT"), (70, 750))
        self.refresh_riwayat()

    def refresh_riwayat(self):
        if not hasattr(self, "tabel_riwayat") or not self.tabel_riwayat.winfo_exists():
            return
        for row in self.tabel_riwayat.get_children():
            self.tabel_riwayat.delete(row)
        for i, catatan in enumerate(self.ambil_semua_riwayat(), start=1):
            self.tabel_riwayat.insert("", "end", values=(i, catatan))

    def tambah_riwayat(self):
        catatan = simpledialog.askstring("Tambah Riwayat", "Masukkan catatan riwayat:", parent=self.root)
        if catatan and catatan.strip():
            self.riwayat_paket.tambah(catatan.strip())
            self.simpan_semua()
            self.refresh_riwayat()

    def cari_riwayat(self):
        target = simpledialog.askstring("Cari Riwayat", "Masukkan kata/catatan yang dicari:", parent=self.root)
        if target is None:
            return
        data = self.ambil_semua_riwayat()
        cocok = [f"{i+1}. {x}" for i, x in enumerate(data) if target.lower() in str(x).lower()]
        messagebox.showinfo("Hasil pencarian", "\n".join(cocok) if cocok else "Riwayat tidak ditemukan.")

    def hapus_riwayat(self):
        selected = self.tabel_riwayat.selection()
        if not selected:
            messagebox.showwarning("Pilih data", "Pilih catatan riwayat terlebih dahulu.")
            return
        catatan = self.tabel_riwayat.item(selected[0], "values")[1]
        if messagebox.askyesno("Konfirmasi", "Hapus catatan riwayat terpilih?"):
            self.riwayat_paket.hapus(catatan)
            self.simpan_semua()
            self.refresh_riwayat()

    def tampilkan_antrean(self):
        self.bersihkan()
        self.judul_halaman("Antrean Pengiriman", "Kelola antrean paket menggunakan Queue (First In, First Out).")
        bar = tk.Frame(self.content, bg=BACKGROUND)
        bar.pack(fill="x", pady=(0, 14))
        self.tombol(bar, "+ Masukkan ke Antrean", self.tambah_antrean).pack(side="left", padx=(0, 8))
        self.tombol(bar, "Proses Pengiriman", self.proses_antrean, STEEL_BLUE).pack(side="left", padx=8)
        self.tombol(bar, "Lihat Front / Rear", self.info_antrean, DEEP_BLUE).pack(side="left", padx=8)
        panel = self.panel_tabel("Urutan Antrean (Front ke Rear)")
        self.tabel_antrean = self.buat_tabel(panel, ("nomor", "id"), ("URUTAN", "ID PAKET"), (100, 300))
        self.refresh_antrean()

    def refresh_antrean(self):
        if not hasattr(self, "tabel_antrean") or not self.tabel_antrean.winfo_exists():
            return
        for row in self.tabel_antrean.get_children():
            self.tabel_antrean.delete(row)
        for i, id_p in enumerate(self.antrean_pengiriman.data, start=1):
            self.tabel_antrean.insert("", "end", values=(i, id_p))

    def tambah_antrean(self):
        id_p = simpledialog.askstring("Antrean Pengiriman", "Masukkan ID paket:", parent=self.root)
        if not id_p:
            return
        id_p = id_p.strip().upper()
        if self.daftar_paket.cari_paket(id_p) == -1:
            messagebox.showwarning("Paket tidak ditemukan", "ID paket belum terdaftar pada Data Paket.")
            return
        if id_p in self.antrean_pengiriman.data:
            messagebox.showwarning("Sudah di antrean", "Paket tersebut sudah ada di antrean.")
            return
        self.antrean_pengiriman.enqueue(id_p)
        self.simpan_semua()
        self.refresh_antrean()

    def proses_antrean(self):
        if self.antrean_pengiriman.is_empty():
            messagebox.showinfo("Antrean kosong", "Belum ada paket dalam antrean.")
            return
        id_p = self.antrean_pengiriman.dequeue()
        self.ubah_status_paket(id_p, "Dikirim")
        self.simpan_semua()
        self.refresh_antrean()
        messagebox.showinfo("Pengiriman diproses", f"Paket {id_p} telah diproses untuk pengiriman.")

    def info_antrean(self):
        if self.antrean_pengiriman.is_empty():
            messagebox.showinfo("Antrean", "Antrean masih kosong.")
        else:
            data = self.antrean_pengiriman.data
            messagebox.showinfo("Front dan Rear", f"Front: {data[0]}\nRear: {data[-1]}\nJumlah antrean: {len(data)}")

    def tampilkan_graph(self):
        self.bersihkan()
        self.judul_halaman("Jaringan Distribusi", "Kelola hubungan antarwilayah menggunakan Graph.")
        bar = tk.Frame(self.content, bg=BACKGROUND)
        bar.pack(fill="x", pady=(0, 14))
        self.tombol(bar, "+ Tambah Wilayah", self.tambah_wilayah).pack(side="left", padx=(0, 8))
        self.tombol(bar, "+ Tambah Jalur", self.tambah_jalur, STEEL_BLUE).pack(side="left", padx=8)
        self.tombol(bar, "BFS", self.jalankan_bfs, DEEP_BLUE).pack(side="left", padx=8)
        self.tombol(bar, "DFS", self.jalankan_dfs, DEEP_BLUE).pack(side="left", padx=8)
        panel = self.panel_tabel("Daftar Wilayah dan Jalur Distribusi")
        self.tabel_graph = self.buat_tabel(panel, ("wilayah", "tetangga"), ("WILAYAH", "TERHUBUNG DENGAN"), (220, 500))
        self.refresh_graph()

    def refresh_graph(self):
        if not hasattr(self, "tabel_graph") or not self.tabel_graph.winfo_exists():
            return
        for row in self.tabel_graph.get_children():
            self.tabel_graph.delete(row)
        for wilayah, tetangga in self.jaringan.adjacency_list.items():
            self.tabel_graph.insert("", "end", values=(wilayah, ", ".join(tetangga) if tetangga else "-"))

    def tambah_wilayah(self):
        nama = simpledialog.askstring("Tambah Wilayah", "Nama wilayah/gudang:", parent=self.root)
        if not nama or not nama.strip():
            return
        nama = nama.strip()
        if nama in self.jaringan.adjacency_list:
            messagebox.showwarning("Sudah ada", "Wilayah tersebut sudah terdaftar.")
            return
        self.jaringan.tambah_wilayah(nama)
        self.simpan_semua()
        self.refresh_graph()

    def tambah_jalur(self):
        asal = simpledialog.askstring("Tambah Jalur", "Nama wilayah pertama:", parent=self.root)
        if not asal:
            return
        tujuan = simpledialog.askstring("Tambah Jalur", "Nama wilayah kedua:", parent=self.root)
        if not tujuan:
            return
        asal, tujuan = asal.strip(), tujuan.strip()
        if not asal or not tujuan or asal == tujuan:
            messagebox.showwarning("Input tidak valid", "Masukkan dua wilayah berbeda.")
            return
        self.jaringan.tambah_jalur(asal, tujuan)
        self.simpan_semua()
        self.refresh_graph()
        messagebox.showinfo("Berhasil", f"Jalur {asal} ↔ {tujuan} berhasil ditambahkan.")

    def jalankan_bfs(self):
        self.proses_traversal("BFS")

    def jalankan_dfs(self):
        self.proses_traversal("DFS")

    def proses_traversal(self, metode):
        if not self.jaringan.adjacency_list:
            messagebox.showinfo("Graph kosong", "Tambahkan wilayah dan jalur terlebih dahulu.")
            return
        mulai = simpledialog.askstring("Traversal " + metode, "Mulai dari wilayah:", parent=self.root)
        if not mulai:
            return
        mulai = mulai.strip()
        hasil = self.jaringan.bfs(mulai) if metode == "BFS" else self.jaringan.dfs(mulai)
        if hasil:
            messagebox.showinfo("Hasil " + metode, "Urutan kunjungan:\n\n" + " → ".join(hasil))
        else:
            messagebox.showwarning("Wilayah tidak ditemukan", "Wilayah awal tidak ada pada Graph.")

    def tampilkan_stack(self):
        self.bersihkan()
        self.judul_halaman("Riwayat Status", "Lihat perubahan status paket dan batalkan perubahan terakhir menggunakan Stack.")
        bar = tk.Frame(self.content, bg=BACKGROUND)
        bar.pack(fill="x", pady=(0, 14))
        self.tombol(bar, "Ubah Status Paket", self.form_ubah_status).pack(side="left", padx=(0, 8))
        self.tombol(bar, "Undo Perubahan Terakhir", self.undo_status, DANGER).pack(side="left", padx=8)
        self.tombol(bar, "Refresh", self.refresh_stack, DEEP_BLUE).pack(side="right")
        panel = self.panel_tabel("Riwayat Perubahan Status (TOP berada paling atas)")
        self.tabel_stack = self.buat_tabel(
            panel, ("nomor", "id", "lama", "baru"),
            ("URUTAN", "ID PAKET", "STATUS LAMA", "STATUS BARU"),
            (90, 150, 200, 200)
        )
        self.refresh_stack()

    def refresh_stack(self):
        if not hasattr(self, "tabel_stack") or not self.tabel_stack.winfo_exists():
            return
        for row in self.tabel_stack.get_children():
            self.tabel_stack.delete(row)
        for i, item in enumerate(reversed(self.riwayat_status.data), start=1):
            if isinstance(item, dict):
                self.tabel_stack.insert(
                    "", "end",
                    values=(i, item.get("id_paket", "-"), item.get("status_lama", "-"), item.get("status_baru", "-"))
                )
            else:
                self.tabel_stack.insert("", "end", values=(i, "-", "-", str(item)))

    def form_ubah_status(self):
        values = self.form_dialog("Ubah Status Paket", [
            ("id", "ID Paket"), ("status", "Status Baru")
        ])
        if not values:
            return
        id_p = values["id"].upper()
        if self.daftar_paket.cari_paket(id_p) == -1:
            messagebox.showwarning("Paket tidak ditemukan", "ID paket tidak terdaftar.")
            return
        if self.ubah_status_paket(id_p, values["status"]):
            self.refresh_stack()
            messagebox.showinfo("Berhasil", "Status paket berhasil diperbarui.")
        else:
            messagebox.showinfo("Tidak ada perubahan", "Status paket sama dengan status sebelumnya.")

    def undo_status(self):
        if self.riwayat_status.is_empty():
            messagebox.showinfo("Stack kosong", "Tidak ada perubahan status untuk dibatalkan.")
            return
        perubahan = self.riwayat_status.pop()
        if isinstance(perubahan, dict):
            id_p = perubahan.get("id_paket")
            idx = self.daftar_paket.cari_paket(id_p)
            if idx != -1:
                paket = dict(self.daftar_paket.ambil(idx))
                paket["status"] = perubahan["status_lama"]
                self.daftar_paket.ubah(idx, paket)
                self.riwayat_paket.tambah(
                    f"Undo: status paket {id_p} dikembalikan menjadi {perubahan['status_lama']}."
                )
        self.simpan_semua()
        self.refresh_stack()
        messagebox.showinfo("Undo berhasil", "Perubahan status terakhir berhasil dibatalkan.")

    def saat_tutup(self):
        try:
            self.simpan_semua()
        except Exception as error:
            if not messagebox.askyesno(
                "Penyimpanan gagal",
                f"Data terakhir gagal disimpan:\n{error}\n\nTetap tutup aplikasi?"
            ):
                return
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = LogiManage(root)
    root.protocol("WM_DELETE_WINDOW", app.saat_tutup)
    root.mainloop()
