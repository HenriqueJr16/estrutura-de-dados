from pilha import Pilha
from random import randrange
from time import sleep, perf_counter
from os import system, name


N = 15
VELOCIDADE = 0.10

LIVRE = 0
PAREDE = 1
VISITADA = 2
BECO = 3

# Cores do terminal
VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
AZUL = "\033[94m"
CINZA = "\033[90m"
RESET = "\033[0m"


def limpar_tela():
    """ Limpa o terminal """

    if name == "nt":
        system("cls")
    else:
        system("clear")


def cria():
    """ Cria um labirinto aleatório """

    L = []

    for i in range(N):
        linha = []

        for j in range(N):
            linha.append(PAREDE)

        L.append(linha)

    # Define as posições internas
    for i in range(1, N - 1):
        for j in range(1, N - 1):

            if randrange(3) == 0:
                L[i][j] = PAREDE
            else:
                L[i][j] = LIVRE

    # Entrada
    L[1][1] = LIVRE

    # Saída
    L[N - 2][N - 1] = LIVRE

    return L


def exibe(i, j, L):
    """ Exibe o labirinto e a posição do rato """

    limpar_tela()

    print("=" * 34)
    print("     LABIRINTO - BACKTRACKING")
    print("=" * 34)
    print()

    for linha in range(N):
        for coluna in range(N):

            if linha == i and coluna == j:
                print(f"{AMARELO}R{RESET}", end=" ")

            elif linha == N - 2 and coluna == N - 1:
                print(f"{AZUL}S{RESET}", end=" ")

            elif L[linha][coluna] == PAREDE:
                print(f"{CINZA}█{RESET}", end=" ")

            elif L[linha][coluna] == LIVRE:
                print(" ", end=" ")

            elif L[linha][coluna] == VISITADA:
                print(f"{VERDE}.{RESET}", end=" ")

            elif L[linha][coluna] == BECO:
                print(f"{VERMELHO}░{RESET}", end=" ")

        print()

    print()
    print("LEGENDA:")
    print(f"{AMARELO}R{RESET} - Rato")
    print(f"{AZUL}S{RESET} - Saída")
    print(f"{CINZA}█{RESET} - Parede")
    print(f"{VERDE}.{RESET} - Caminho visitado")
    print(f"{VERMELHO}░{RESET} - Beco")
    print()


def sai(L, animar=False, estatisticas=None):
    """ Procura a saída utilizando uma pilha """

    i = 1
    j = 1

    p = Pilha()

    movimentos = 0
    retrocessos = 0
    exploradas = 0

    inicio = perf_counter()

    while True:

        if L[i][j] == LIVRE:
            exploradas += 1

        L[i][j] = VISITADA

        if animar:
            exibe(i, j, L)
            print(f"Movimentos: {movimentos}")
            print(f"Retrocessos: {retrocessos}")
            print(f"Posições exploradas: {exploradas}")
            sleep(VELOCIDADE)

        # Verifica se encontrou a saída
        if i == N - 2 and j == N - 1:
            encontrou = True
            break

        # Tenta ir para a direita
        if L[i][j + 1] == LIVRE:
            p.empilhar((i, j))
            j += 1
            movimentos += 1

        # Tenta ir para baixo
        elif L[i + 1][j] == LIVRE:
            p.empilhar((i, j))
            i += 1
            movimentos += 1

        # Tenta ir para a esquerda
        elif L[i][j - 1] == LIVRE:
            p.empilhar((i, j))
            j -= 1
            movimentos += 1

        # Tenta ir para cima
        elif L[i - 1][j] == LIVRE:
            p.empilhar((i, j))
            i -= 1
            movimentos += 1

        # Acabaram as possibilidades
        elif p.vazia():
            L[i][j] = BECO
            encontrou = False
            break

        # Retrocede para a posição anterior
        else:
            L[i][j] = BECO

            i, j = p.desempilhar()

            retrocessos += 1
            movimentos += 1

    tempo = perf_counter() - inicio

    if encontrou:
        caminho = p.tamanho()
    else:
        caminho = 0

    if estatisticas is not None:
        estatisticas["movimentos"] = movimentos
        estatisticas["retrocessos"] = retrocessos
        estatisticas["exploradas"] = exploradas
        estatisticas["caminho"] = caminho
        estatisticas["tempo"] = tempo

    if animar:
        if encontrou:
            exibe(i, j, L)
        else:
            exibe(-1, -1, L)

    return encontrou


def main():

    while True:

        L = cria()
        estatisticas = {}

        exibe(1, 1, L)

        input("Pressione ENTER para iniciar a busca...")

        resultado = sai(L, True, estatisticas)

        print("=" * 34)
        print("        RESULTADO DA BUSCA")
        print("=" * 34)

        if resultado:
            print(f"{VERDE}Saída encontrada!{RESET}")
        else:
            print(f"{VERMELHO}Não existe saída!{RESET}")

        print()
        print(f"Movimentos: {estatisticas['movimentos']}")
        print(f"Retrocessos: {estatisticas['retrocessos']}")
        print(f"Posições exploradas: {estatisticas['exploradas']}")

        if resultado:
            print(f"Caminho final: {estatisticas['caminho']} passos")

        print(f"Tempo: {estatisticas['tempo']:.2f} segundos")

        print("=" * 34)

        opcao = input(
            "ENTER para repetir ou S para sair: "
        )

        if opcao.lower() == "s":
            break


if __name__ == "__main__":
    main()