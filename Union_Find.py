class UnionFind:
    def __init__(self, vertices):
        self.chefe = dict(zip(vertices, vertices))
        self.alt = dict(zip(vertices, [0] * len(vertices)))

    def find(self, v): # Encontra o chefe de v
        if self.chefe[v] != v:
            self.chefe[v] = self.find(self.chefe[v])  # Path compression
        return self.chefe[v]

    def union(self, r, s): # Decide um chefe maior entre r e s pelo de maior rank.
        # Union by rank
        if self.alt[r] > self.alt[s]:
            self.chefe[s] = r
        else:
            self.chefe[r] = s
            if self.alt[r] == self.alt[s]:
                self.alt[s] += 1

if __name__ == "__main__":
    def ComponentesConexos(vertices, arestas):
        c = len(vertices)
        uf = UnionFind(vertices)
        for (u, v) in arestas:
            r = uf.find(u)
            s = uf.find(v)
            if r != s:
                uf.union(r, s)
                c -= 1
        return c
    
    vertices = [1, 2, 3, 4, 5, 6]
    arestas = [(1, 2), (2, 3), (4, 5)]
    print("Numero de componentes conexos:", ComponentesConexos(vertices, arestas))