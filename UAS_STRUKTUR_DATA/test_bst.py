from models.paket import paket
from struktur_data.bst import BST

def buat_tree(urutan):
    t = BST()
    for k in urutan:
        id_p = f"PKT{k:03d}"
        t.insert(id_p, paket(id_p, "Barang", 1.0, "Bandung"))
    return t

print("=== TREE 1: data acak ===")
t1 = buat_tree([50, 30, 70, 20, 40, 60, 80])
t1.tampil_tree()
print ("Preorder:", t1.preorder())
print ("inorder:", t1.inorder())
print ("Postorder:", t1.postorder())
t1.info()
print(t1.search("PKT060"), "| langkah:", t1.langkah_terakhir)
print(t1.search("PKT999"), "| langkah:", t1.langkah_terakhir)

print("\n=== TREE 2: data sudah urut (skewed) ===")
t2 = buat_tree([10, 20, 30, 40, 50, 60, 70])
t2.tampil_tree()
t2.info()
t2.search("PKT070")
print("langkah cari PKT070:", t2.langkah_terakhir)
