from teste import Tree

class No:
    def __init__(self, chave):
        self.chave = chave

class Heap:
    def __init__(self):
        self.heap = []
        self.tree = Tree()
    
    def subir(self, i):
        j = i // 2
        if j >= 1 and self.heap[i-1].chave > self.heap[j-1].chave: # Se o filho for maior que o pai, troca
            self.heap[i-1], self.heap[j-1] = self.heap[j-1], self.heap[i-1]
            self.tree.actions += [[self.tree.arrow(i-1, j-1, text='>'), self.tree.text(1, 0, f'Subindo {self.heap[j-1].chave}')],
                                  [self.tree.label((i-1,j-1))],
                                  [self.tree.label((i-1,j-1), remove=True), self.tree.arrow(i-1, j-1, text='>', remove=True), self.tree.text(1, 0, f'Subindo {self.heap[j-1].chave}', remove=True)]]
            self.subir(j) # Continua subindo pela posição que o filho agora ocupa

    def descer(self, i, n=None):
        if n is None:
            n = len(self.heap)

        j = 2 * i
        if j <= n:
            if j < n and self.heap[j].chave > self.heap[j-1].chave: # Pegue o menor filho de i
                j += 1
            if self.heap[i-1].chave < self.heap[j-1].chave: # Se o pai for menor que o filho, troca
                self.heap[i-1], self.heap[j-1] = self.heap[j-1], self.heap[i-1]
                self.tree.actions += [[self.tree.arrow(j-1, i-1, text='>'), self.tree.text(1, 0, f'Descendo {self.heap[i-1].chave}')],
                                      [self.tree.label((i-1,j-1))],
                                      [self.tree.label((i-1,j-1), remove=True), self.tree.arrow(j-1, i-1, text='>', remove=True), self.tree.text(1, 0, f'Descendo {self.heap[i-1].chave}', remove=True)]]
                self.descer(j, n) # Continua descendo pela posição que o pai agora ocupa
    
    def inserir(self, chave):
        novo_no = No(chave)
        self.heap.append(novo_no) # Adiciona novo nó ao final do heap
        self.tree.create(len(self.heap))
        self.tree.actions[-1] += [self.tree.label(len(self.heap)-1, chave)]
        self.tree.actions.insert(-1,[self.tree.text(-1, 0, f'Inserindo {chave}')])
        self.subir(len(self.heap)) # Restabelece a propriedade do heap subindo o novo nó
        self.tree.actions += [[self.tree.text(-1, 0, f'Inserindo {chave}', remove=True)]]

    def remover(self, n=None):
        if n is None:
            n = len(self.heap)

        if n == 0:
            raise Exception("Underflow")
        self.heap[0] = self.heap[n-1] # Move o último nó para a raiz
        self.heap.pop()
        self.tree.actions += [[self.tree.text(-1, 0, 'Removendo raiz'), self.tree.pointer(0), self.tree.pointer(n-1)],
                              [self.tree.pointer(0, remove=True), self.tree.pointer(n-1, remove=True)],
                              [self.tree.node(n-1, remove=True), self.tree.label(0, self.heap[0].chave)],
                              [self.tree.text(-1, 0, 'Removendo raiz', remove=True)]]
        self.descer(1, n-1) # Restabelece a propriedade do heap descendo a nova raiz

    def construir(self, S):
        self.heap = [No(chave) for chave in S]
        self.tree.create(len(self.heap))
        self.tree.actions[-1] += [self.tree.label(i, no.chave) for i, no in enumerate(self.heap)]
        self.arranjar(len(self.heap))
    
    def arranjar(self, n=None):
        if n is None:
            n = len(self.heap)
        
        self.tree.actions += [[self.tree.text(-1, 0, 'Arranjando heap')]]
        for i in range(n // 2, 0, -1): # Aplica descer do nó pai de n até a raiz (para considerar todas as folhas), efetivando a propriedade do heap
            self.descer(i, n)
        self.tree.actions += [[self.tree.text(-1, 0, 'Arranjando heap', remove=True)]]
    
    def heapsort(self, S):
        self.construir(S)
        m = len(self.heap)
        while m > 1:
            self.heap[0], self.heap[m-1] = self.heap[m-1], self.heap[0] # Troca a raiz com o nó de índice igual a m
            self.tree.actions += [[self.tree.arrow(0, m-1, text='Troca')],
                                  [self.tree.label((0, m-1))],
                                  [self.tree.arrow(0, m-1, text='Troca', remove=True)]]
            m -= 1 # m vai diminuindo até restar apenas a raiz
            self.descer(1, m) # Restabelece a propriedade do heap descendo a nova raiz, pulando os de índice m ou maior, já ordenados

if __name__ == "__main__":
    from teste import Animate
    h = Heap()
    h.heapsort([5, 3, 8, 4, 2, 7, 1, 6])
    print([no.chave for no in h.heap])
    anim = Animate(h.tree.position, h.tree.actions, 'Heapsort', timestep=500, repeat=False)
    anim.show()