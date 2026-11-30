
from labirinto import cria, sai
from labirinto import N, LIVRE, PAREDE, VISITADA


def test_tamanho_labirinto():
    L = cria()

    assert len(L) == 15

    for linha in L:
        assert len(linha) == 15


def test_posicao_inicial():
    L = cria()

    assert L[1][1] == LIVRE


def test_posicao_saida():
    L = cria()

    assert L[N - 2][N - 1] == LIVRE


def test_bordas():
    L = cria()

    for i in range(N):

        assert L[0][i] == PAREDE
        assert L[N - 1][i] == PAREDE
        assert L[i][0] == PAREDE

        if i != N - 2:
            assert L[i][N - 1] == PAREDE


def test_labirinto_com_saida():

    L = [[PAREDE for j in range(N)]
         for i in range(N)]

    # Cria um caminho horizontal
    for j in range(1, N - 1):
        L[1][j] = LIVRE

    # Cria um caminho vertical
    for i in range(1, N - 1):
        L[i][N - 2] = LIVRE

    # Abre a saída
    L[N - 2][N - 1] = LIVRE

    assert sai(L) == True
    assert L[N - 2][N - 1] == VISITADA


def test_labirinto_sem_saida():

    L = [[PAREDE for j in range(N)]
         for i in range(N)]

    L[1][1] = LIVRE
    L[N - 2][N - 1] = LIVRE

    assert sai(L) == False


def test_retrocesso():

    L = [[PAREDE for j in range(N)]
         for i in range(N)]

    L[1][1] = LIVRE

    # Cria um beco à direita
    L[1][2] = LIVRE
    L[1][3] = LIVRE

    # Cria o caminho correto para baixo
    for i in range(1, N - 1):
        L[i][1] = LIVRE

    # Cria o caminho até a saída
    for j in range(1, N):
        L[N - 2][j] = LIVRE

    assert sai(L) == True

    # Verifica se os becos foram marcados
    assert L[1][2] == 3
    assert L[1][3] == 3
