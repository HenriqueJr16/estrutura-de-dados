class Lista:

    def __init__(self, capacidade):
        self.capacidade = capacidade
        self.array = [None] * capacidade
        self.tamanho = 0

    def adicionar(self, numero):
        """Adiciona no fim da lista se houver espaço."""

        if self.tamanho < self.capacidade:
            self.array[self.tamanho] = numero
            self.tamanho += 1
            return True
        return False

    def pesquisar(self, numero):
        """Retorna a posição do número ou -1 se não encontrar."""

        for i in range(self.tamanho):
            if self.array[i] == numero:
                return i
        return -1

    def obter(self, posicao):
        """Retorna o número da posição ou None se ela não existir."""

        if 0 <= posicao < self.tamanho:
            return self.array[posicao]
        return None

    def inserir(self, posicao, numero):
        """Insere um número na posição indicada, deslocando os demais."""

        if self.tamanho >= self.capacidade:
            return False

        if posicao < 0 or posicao > self.tamanho:
            return False

        for i in range(self.tamanho, posicao, -1):
            self.array[i] = self.array[i - 1]

        self.array[posicao] = numero
        self.tamanho += 1
        return True

    def remover(self, posicao):
        """Remove o número da posição e desloca os demais para a esquerda."""

        if posicao < 0 or posicao >= self.tamanho:
            return False

        for i in range(posicao, self.tamanho - 1):
            self.array[i] = self.array[i + 1]

        self.tamanho -= 1
        self.array[self.tamanho] = None
        return True

    def remover_numero(self, numero):
        """Remove a primeira ocorrência do número encontrado."""

        posicao = self.pesquisar(numero)

        if posicao == -1:
            return False

        return self.remover(posicao)