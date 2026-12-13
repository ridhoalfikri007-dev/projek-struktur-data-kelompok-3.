class BSTNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None
        self.ukuran = 0
        self.langkah_terakhir = 0

    def insert(self, key, data):
        node_baru = BSTNode(key, data)
        if self.root is None:
            self.root = node_baru
            self.ukuran += 1
            return True
        cur = self.root
        while True:
            if key == cur.key:
                cur.data = data
                return False
            elif key < cur.key:
                if cur.left is None:
                    cur.left = node_baru
                    break
                cur = cur.left
            else:
                if cur.right is None:
                    cur.right = node_baru
                    break
                cur = cur.right
        self.ukuran += 1
        return True

    def search(self, key):
        self.langkah_terakhir = 0
        cur = self.root
        while cur is not None:
            self.langkah_terakhir += 1
            if key == cur.key:
                return cur.data
            elif key < cur.key:
                cur = cur.left
            else:
                cur = cur.right
        return None

    # ------- traversal -------
    def preorder(self):
        hasil = []
        self._preorder(self.root, hasil)
        return hasil

    def _preorder(self, node, hasil):
        if node is not None:
            hasil.append(node.key)
            self._preorder(node.left, hasil)
            self._preorder(node.right, hasil)

    def inorder(self):
        hasil = []
        self._inorder(self.root, hasil)
        return hasil

    def _inorder(self, node, hasil):
        if node is not None:
            self._inorder(node.left, hasil)
            hasil.append(node.key)
            self._inorder(node.right, hasil)

    def postorder(self):
        hasil = []
        self._postorder(self.root, hasil)
        return hasil

    def _postorder(self, node, hasil):
        if node is not None:
            self._postorder(node.left, hasil)
            self._postorder(node.right, hasil)
            hasil.append(node.key)

    # ------- bentuk tree -------
    def tinggi(self):
        return self._tinggi(self.root)

    def _tinggi(self, node):
        if node is None:
            return 0
        return 1 + max(self._tinggi(node.left), self._tinggi(node.right))

    def tinggi_ideal(self):
        return self.ukuran.bit_length()

    def tampil_tree(self):
        if self.root is None:
            print("(tree kosong)")
            return
        print("(kanan di atas, kiri di bawah; makin menjorok = makin dalam)")
        self._tampil(self.root, 0)

    def _tampil(self, node, level):
        if node is not None:
            self._tampil(node.right, level + 1)
            print("      " * level + str(node.key))
            self._tampil(node.left, level + 1)

    def info(self):
        print(f"Jumlah node : {self.ukuran}")
        print(f"Tinggi tree : {self.tinggi()} (tinggi ideal: {self.tinggi_ideal()})")
        if self.tinggi() > self.tinggi_ideal() + 1:
            print("Bentuk      : condong / skewed")
        else:
            print("Bentuk      : cukup seimbang / balanced")

    # ------- delete -------
    def _minimum(self, node):
        while node.left is not None:
            node = node.left
        return node

    def delete(self, key):
        ukuran_awal = self.ukuran
        self.root = self._delete(self.root, key)
        return self.ukuran < ukuran_awal

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None and node.right is None:
                self.ukuran -= 1
                return None
            if node.left is None:
                self.ukuran -= 1
                return node.right
            if node.right is None:
                self.ukuran -= 1
                return node.left
            suksesor = self._minimum(node.right)
            node.key = suksesor.key
            node.data = suksesor.data
            node.right = self._delete(node.right, suksesor.key)
        return node

        