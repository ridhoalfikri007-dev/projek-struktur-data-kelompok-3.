
class GraphDistribusi:
    def __init__(self):
        self.adjacency_list = {}

    def tambah_wilayah(self, wilayah):
        if wilayah not in self.adjacency_list:
            self.adjacency_list[wilayah] = []

    def tambah_jalur(self, wilayah1, wilayah2):
        self.tambah_wilayah(wilayah1)
        self.tambah_wilayah(wilayah2)

        if wilayah2 not in self.adjacency_list[wilayah1]:
            self.adjacency_list[wilayah1].append(wilayah2)

        if wilayah1 not in self.adjacency_list[wilayah2]:
            self.adjacency_list[wilayah2].append(wilayah1)

    def tampilkan_graph(self):
        print("\n=== JARINGAN DISTRIBUSI ===")
        for wilayah, tetangga in self.adjacency_list.items():
            print(f"{wilayah} -> {tetangga}")

    def bfs(self, mulai):
        if mulai not in self.adjacency_list:
            return []

        dikunjungi = []
        antrean = [mulai]

        while antrean:
            wilayah = antrean.pop(0)

            if wilayah not in dikunjungi:
                dikunjungi.append(wilayah)

                for tetangga in self.adjacency_list[wilayah]:
                    if tetangga not in dikunjungi:
                        antrean.append(tetangga)

        return dikunjungi

    def dfs(self, mulai):
        if mulai not in self.adjacency_list:
            return []

        dikunjungi = []
        stack = [mulai]

        while stack:
            wilayah = stack.pop()

            if wilayah not in dikunjungi:
                dikunjungi.append(wilayah)

                for tetangga in reversed(self.adjacency_list[wilayah]):
                    if tetangga not in dikunjungi:
                        stack.append(tetangga)

        return dikunjungi


if __name__ == "__main__":
    graph = GraphDistribusi()

    graph.tambah_jalur("Gudang A", "Gudang B")
    graph.tambah_jalur("Gudang A", "Gudang C")
    graph.tambah_jalur("Gudang B", "Gudang D")
    graph.tambah_jalur("Gudang C", "Gudang E")

    graph.tampilkan_graph()

    print("\nHasil BFS:")
    print(graph.bfs("Gudang A"))

    print("\nHasil DFS:")
    print(graph.dfs("Gudang A"))
