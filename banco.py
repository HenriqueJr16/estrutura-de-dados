
from fila import Fila
from random import randrange

EXPEDIENTE = 14400


def cliente_chegou():
    """ Verifica se um cliente chegou ao banco """

    return randrange(30) == 0


def inicia_transacao():
    """ Sorteia uma transação e retorna sua duração """

    transacao = randrange(3)

    if transacao == 0:
        return 60

    elif transacao == 1:
        return 90

    else:
        return 120


def simular():
    """ Simula o atendimento bancário """

    fila = Fila()

    guiches = [0, 0, 0]

    cronometro = 0
    tempo_total = 0
    clientes_atendidos = 0
    clientes_recebidos = 0
    maior_fila = 0

    while cronometro < EXPEDIENTE:

        # Verifica se chegou um cliente
        if cliente_chegou():
            fila.enfileirar(cronometro)
            clientes_recebidos += 1

        # Verifica o tamanho da fila
        if fila.tamanho() > maior_fila:
            maior_fila = fila.tamanho()

        # Verifica os guichês disponíveis
        for i in range(3):

            if guiches[i] == 0 and not fila.vazia():

                horario_entrada = fila.desenfileirar()

                tempo_espera = cronometro - horario_entrada

                tempo_total += tempo_espera

                clientes_atendidos += 1

                guiches[i] = inicia_transacao()

        # Decrementa o tempo dos guichês ocupados
        for i in range(3):

            if guiches[i] > 0:
                guiches[i] -= 1

        # Avança o cronômetro
        cronometro += 1

    # Calcula o tempo médio de espera
    if clientes_atendidos > 0:
        media = tempo_total / clientes_atendidos
    else:
        media = 0

    print("===== SIMULAÇÃO BANCÁRIA =====")

    print("Clientes recebidos:", clientes_recebidos)
    print("Atendimentos iniciados:", clientes_atendidos)
    print("Clientes restantes na fila:", fila.tamanho())
    print("Maior tamanho da fila:", maior_fila)
    print("Tempo total de espera:", tempo_total, "s")
    print(f"Tempo médio de espera: {media:.2f} s")
    print(f"Tempo médio em minutos: {media / 60:.2f}")


if __name__ == "__main__":
    simular()
