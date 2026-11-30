
from pilha import Pilha
from random import randrange

N = 15

LIVRE = 0
PAREDE = 1
VISITADA = 2
BECO = 3


def cria():
    """ Cria um labirinto aleatório """

    L = []

    for i in range(N):
        linha = []

        for j in range(N):
            linha.append(PAREDE)

        L.append(linha)

    # Define as posições internas aleatoriamente
    for i in range(1, N - 1):
        for j in range(1, N - 1):

            if randrange(3) == 0:
                L[i][j] = PAREDE
            else:
                L[i][j] = LIVRE

    # Posição inicial do rato
    L[1][1] = LIVRE

    # Posição da saída
    L[N - 2][N - 1] = LIVRE

    return L


def exibe(i, j, L):
    """ Exibe o labirinto e a posição do rato """

    for linha in range(N):
        for coluna in range(N):

            if linha == i and coluna == j:
                print("R", end=" ")

            elif L[linha][coluna] == PAREDE:
                print("#", end=" ")

            elif L[linha][coluna] == LIVRE:
                print(" ", end=" ")

            elif L[linha][coluna] == VISITADA:
                print(".", end=" ")

            elif L[linha][coluna] == BECO:
                print("X", end=" ")

        print()

    print()


def sai(L):
    """ Procura a saída utilizando uma pilha """

    i = 1
    j = 1

    p = Pilha()

    while True:

        L[i][j] = VISITADA

        # Verifica se encontrou a saída
        if i == N - 2 and j == N - 1:
            exibe(i, j, L)
            return True

        # Tenta ir para a direita
        if L[i][j + 1] == LIVRE:
            p.empilhar(i * 100 + j)
            j += 1

        # Tenta ir para baixo
        elif L[i + 1][j] == LIVRE:
            p.empilhar(i * 100 + j)
            i += 1

        # Tenta ir para a esquerda
        elif L[i][j - 1] == LIVRE:
            p.empilhar(i * 100 + j)
            j -= 1

        # Tenta ir para cima
        elif L[i - 1][j] == LIVRE:
            p.empilhar(i * 100 + j)
            i -= 1

        # Verifica se acabaram as possibilidades
        elif p.vazia():
            L[i][j] = BECO
            exibe(i, j, L)
            return False

        # Retrocede para a posição anterior
        else:
            L[i][j] = BECO

            i = p.topo() // 100
            j = p.desempilhar() % 100

        exibe(i, j, L)


def main():

    while True:

        L = cria()

        print("Labirinto inicial:")
        exibe(1, 1, L)

        if sai(L):
            print("Saída encontrada!")
        else:
            print("Não existe saída!")

        opcao = input(
            "Pressione ENTER para repetir ou S para sair: "
        )

        if opcao.lower() == "s":
            break


if __name__ == "__main__":
    main()

