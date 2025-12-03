from teste import Tree

class No:
    def __init__(self, chave):
        self.esq = None
        self.dir = None
        self.chave = chave
        self.bal = 0
        self.index = 1

class AVL:
    def __init__(self):
        self.tree = Tree()
        self.n = 0

    def parseNode(self, pt):
        return No(None) if pt is None else pt

    def inserir(self, x, pt):
        def f(x, pt):
            self.tree.create(self.n)
            self.tree.actions[-1] += [self.tree.label(pt.index, x)]
            self.tree.actions.insert(-1,[self.tree.text(-1, 0, f'Inserindo {x}')])
        self.n += 1
        if pt is None: # Se o ponteiro é nulo (que será algum filho das folhas encontradas abaixo), insere o novo nó nele.
            pt = No(x)
            if self.n == 1:
                f(x, pt)
            return pt,True

        if x < pt.chave:
            pt.esq,h = self.inserir(x, pt.esq) # Procura recursivamente à esquerda, até achar uma folha.
            pt.esq.index = pt.index * 2
            f(x, pt.esq)
            if h: # h é a variável controle para saber se houve inserção e balanço bem sucedida.
                pt,h = self.AtualizaBalanco(pt, 'esquerda') # Se houve, então atualiza o balanço da subárvore em pt.
        elif x > pt.chave:
            pt.dir,h = self.inserir(x, pt.dir) # Caso não haja à esquerda, faz o mesmo à direita.
            pt.dir.index = pt.index * 2 + 1
            f(x, pt.dir)
            if h:
                pt,h = self.AtualizaBalanco(pt, 'direita')
        else: # Se for igual à outro, então não insere.
            self.tree.actions += [[self.tree.text(-1, 0, f'Inserindo {x}', remove=True)]]
            return False

        self.tree.actions += [[self.tree.text(-1, 0, f'Inserindo {x}', remove=True)]]
        return pt,h
    
    def AtualizaBalanco(self, pt, a):
        h = False # As operações de correção do balanço não serão necessárias, a não ser para os casos do balanço do pai de pt estar em uma direção diferente do de pt.
        if a == 'esquerda': # Se adicionou à esquerda.
            if pt.bal == 1: # h subárvore direita - h subárvore esquerda era 1, mas a esquerda subiu 1, então fica 0.
                pt.bal = 0
            elif pt.bal == 0: # Mesma lógica. Porém, por conta do desbalançeio estar à direita, terá que haver correção no pai de pt.
                pt.bal = -1
                h = True
            elif pt.bal == -1: # Caso em que era -1 e subiu pra -2. Terá que rotacionar à direita para corrigir
                pt = self.RotacoesDireita(pt)
        else: # Se adicionou à direita.
            if pt.bal == -1: # Mesma lógica de antes, porém o que sobe agora é o h subárvore direita.
                pt.bal = 0
            elif pt.bal == 0:
                pt.bal = 1
                h = True
            elif pt.bal == 1: # E aqui sobe pra 2 e então tem que rotacionar à esquerda para corrigir.
                pt = self.RotacoesEsquerda(pt)
        return pt,h

    def RotacoesDireita(self, pt):
        ptu = self.parseNode(pt.esq)
        if ptu.bal == -1: # Troca pt -> pt.esq.dir -> pt.esq -> pt
            pt.esq = ptu.dir
            ptu.dir = pt
            pt.bal = 0
            ptu.bal = 0
            pt = ptu
        else:
            ptv = self.parseNode(ptu.dir)
            ptu.dir = ptv.esq
            ptv.esq = ptu
            pt.esq = ptv.dir
            ptv.dir = pt
            if ptv.bal == -1:
                pt.bal = 1
            else:
                pt.bal = 0
            if ptv.bal == 1:
                ptu.bal = -1
            else:
                ptu.bal = 0
            ptv.bal = 0
            pt = ptv

        return pt
    
    def RotacoesEsquerda(self, pt):
        ptz = self.parseNode(pt.dir)
        if ptz.bal == 1:
            pt.dir = ptz.esq
            ptz.esq = pt
            pt.bal = 0
            ptz.bal = 0
            pt = ptz
        else:
            pty = self.parseNode(ptz.esq)
            ptz.esq = pty.dir
            pty.dir = ptz
            pt.dir = pty.esq
            pty.esq = pt
            if pty.bal == 1:
                pt.bal = -1
            else:
                pt.bal = 0
            if pty.bal == -1:
                ptz.bal = 1
            else:
                ptz.bal = 0
            pty.bal = 0
            pt = pty
        
        return pt
    
    def remover(self, x, pt):
        def remover_passo1(x, pt):
            if x == pt.chave:
                ptfilhoesq = pt.esq
                if ptfilhoesq is None:
                    pt = pt.dir
                    return pt, 0, pt
                else:
                    if ptfilhoesq.dir is None:
                        ptfilhoesq.dir = pt.dir
                        ptfilhoesq.bal = pt.bal
                        pt = ptfilhoesq
                        return pt, 1, pt
                    else:
                        ptpai = BuscarPaiDoMaior(pt.esq)
                        ptmaior = ptpai.dir
                        ptpai.dir = ptmaior.esq
                        ptmaior.esq = pt.esq
                        ptmaior.dir = pt.dir
                        ptmaior.bal = pt.bal
                        pt = ptmaior
                        return ptpai, -1, pt
            elif x < pt.chave:
                ptaux, k, pt = remover_passo1(x, pt.esq)
                if ptaux is None:
                    return pt, 1, pt
                else:
                    return ptaux, k, pt
            else:
                ptaux, k, pt = remover_passo1(x, pt.dir)
                if ptaux is None:
                    return pt, -1, pt
                else:
                    return ptaux, k, pt
        
        def remover_passo2(y, k, pt):
            h = False
            if y == pt.chave:
                h = AtualizaBalancoAposRemocao(pt, k) # Encontrei o erro, tinha interpretado pt como o pt em si, mas não necessariamente será. De qualquer forma, o balanço pode ser alterado sem enviar a raiz de volta.
                # Antes tava h,pt = AtualizaBalancoAposRemocao(pt, k) e um return h,pt no AtualizaBalancoAposRemocao.
            elif y < pt.chave:
                h = remover_passo2(y, k, pt.esq)
                if h:
                    h = AtualizaBalancoAposRemocao(pt, 1)
            else:
                h = remover_passo2(y, k, pt.dir)
                if h:
                    h = AtualizaBalancoAposRemocao(pt, -1)
            
            return h,pt
        
        def AtualizaBalancoAposRemocao(pt, k):
            if k == 0:
                return True
            elif k == -1:
                if pt.bal == 1:
                    pt.bal = 0
                    h = True
                elif pt.bal == 0:
                    pt.bal = -1
                    h = False
                elif pt.bal == -1:
                    pt = self.RotacoesDireita(pt)
                    h = True
            else:
                if pt.bal == -1:
                    pt.bal = 0
                    h = True
                elif pt.bal == 0:
                    pt.bal = 1
                    h = False
                elif pt.bal == 1:
                    pt = self.RotacoesEsquerda(pt)
                    h = True
            
            return h
        
        def BuscarPaiDoMaior(pt): # Recebe o pt.esq percorre o máximo à direita e retorna o pai do mais distante.
            while pt.dir is not None:
                ptpai = pt
                pt = pt.dir
            
            return ptpai
        
        if pt is None:
            raise Exception('Underflow')

        ptaux,k,pt = remover_passo1(x, pt)
        if ptaux is not None:
            pt = remover_passo2(ptaux.chave, k, pt)[1]

            return pt

if __name__ == "__main__":
    avl = AVL()
    raiz = No(0)
    valores = [30, 20, 40, 10, 25, 35, 50, 5, 15]
    for val in valores:
        raiz = avl.inserir(val, raiz)[0]
    
    def print_arvore(no, prefixo="", is_esq=True):
        if no is None:
            return
        
        # Configura os prefixos para ramificação
        print(prefixo + ("└── L: " if is_esq else "├── D: ") + str(no.chave))
        
        # Prepara os novos prefixos para os filhos
        novo_prefixo = prefixo + ("    " if is_esq else "│   ")
        
        # Recursivamente imprime os filhos
        print_arvore(no.dir, novo_prefixo, False)
        print_arvore(no.esq, novo_prefixo, True)
    
    # Exemplo de remoção
    print_arvore(raiz)
    raiz = avl.remover(20, raiz)

    print_arvore(raiz)