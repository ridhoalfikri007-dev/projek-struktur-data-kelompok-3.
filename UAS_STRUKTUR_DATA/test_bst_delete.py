from models.paket import Paket
from struktur_data.bst import BST

t = BST()
for k in [50,30,70,20,40,60,80]:
    id_p = f"PKT{k:03d}"
    t.insert(id_p, Paket(id_p, "Barang", 1.0, "Bandung"))

print("=== TREE AWAL ===")
t.tampil_tree()
print("Inorder:", t.inorder())

print("\n--- Hapus PKT020 (kasus 1: daun) ---")
print("berhasil:", t.delete("PKT020"))
t.tampil_tree()
print("Inorder:", t.inorder())

print("\n--- Hapus PKT030 (kasus 2: satu anak) ---")
print("berhasil:", t.delete("PKT030"))
t.tampil_tree()
print("Inorder:", t.inorder())

print("\n--- Hapus PKT050 (kasus 3: dua anak, root) ---")
print("berhasil:", t.delete("PKT050"))
t.tampil_tree()
print("Inorder:", t.inorder())

print("\n--- Hapus PKT999 (tidak ada) ---")
print("berhasil:", t.delete("PKT999"))
print("Jumlah node:", t.ukuran)   