
from fila import Fila
from random import randrange
from time import sleep
import os


EXPEDIENTE = 14400
QUANTIDADE_GUICHES = 3

# Cores do terminal
VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
AZUL = "\033[94m"
CIANO = "\033[96m"
RESET = "\033[0m"

TRANSACOES = {
    60: "Saque",
    90: "Depósito",
    120: "Pagamento"
}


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


def formatar_tempo(segundos):
    """ Converte segundos para horas, minutos e segundos """

    horas = segundos // 3600
    minutos = (segundos % 3600) // 60
    segundos = segundos % 60

    return f"{horas:02d}:{minutos:02d}:{segundos:02d}"


def limpar_tela():
    """ Limpa o terminal """

    os.system("cls" if os.name == "nt" else "clear")


def exibe(cronometro, guiches, operacoes, fila,
          recebidos, atendidos, tempo_total):
    """ Exibe o funcionamento do banco """

    limpar_tela()

    print(CIANO + "=" * 50)
    print("       SIMULAÇÃO BANCÁRIA V2.0")
    print("=" * 50 + RESET)

    print("Cronômetro:", formatar_tempo(cronometro))

    if cronometro < EXPEDIENTE:
        print("Situação:", VERDE + "ABERTO" + RESET)
    else:
        print("Situação:", AMARELO + "ENCERRANDO" + RESET)

    print("\nGUICHÊS DE ATENDIMENTO")
    print("-" * 50)

    for i in range(QUANTIDADE_GUICHES):

        if guiches[i] == 0:
            print(
                f"Guichê {i + 1}: "
                f"{VERDE}LIVRE{RESET}"
            )

        else:
            print(
                f"Guichê {i + 1}: "
                f"{VERMELHO}OCUPADO{RESET} | "
                f"{operacoes[i]} | "
                f"{guiches[i]}s restantes"
            )

    print("\nFILA DE ESPERA")
    print("-" * 50)

    quantidade = fila.tamanho()

    if quantidade == 0:
        print(VERDE + "Fila vazia" + RESET)
    else:
        print(AMARELO + "[C] " * min(quantidade, 20) + RESET)

        if quantidade > 20:
            print(f"+ {quantidade - 20} clientes")

    print("Clientes aguardando:", quantidade)

    if atendidos > 0:
        media = tempo_total / atendidos
    else:
        media = 0

    print("\nESTATÍSTICAS")
    print("-" * 50)
    print("Clientes recebidos:", recebidos)
    print("Atendimentos iniciados:", atendidos)
    print(f"Tempo médio de espera: {media / 60:.2f} min")

    print(CIANO + "=" * 50 + RESET)


def simular(animar=True):
    """ Simula o atendimento bancário """

    fila = Fila()

    guiches = [0, 0, 0]
    operacoes = ["", "", ""]

    atendimentos_guiche = [0, 0, 0]
    tempo_ocupado = [0, 0, 0]

    cronometro = 0
    tempo_total = 0

    clientes_atendidos = 0
    clientes_recebidos = 0
    clientes_concluidos = 0

    maior_fila = 0
    maior_espera = 0

    saques = 0
    depositos = 0
    pagamentos = 0

    while (
        cronometro < EXPEDIENTE
        or not fila.vazia()
        or any(guiches)
    ):

        # Recebe clientes somente durante o expediente
        if cronometro < EXPEDIENTE and cliente_chegou():

            fila.enfileirar(cronometro)
            clientes_recebidos += 1

        # Registra o maior tamanho da fila
        if fila.tamanho() > maior_fila:
            maior_fila = fila.tamanho()

        # Verifica os guichês disponíveis
        for i in range(QUANTIDADE_GUICHES):

            if guiches[i] == 0 and not fila.vazia():

                horario_entrada = fila.desenfileirar()

                tempo_espera = cronometro - horario_entrada

                tempo_total += tempo_espera

                if tempo_espera > maior_espera:
                    maior_espera = tempo_espera

                clientes_atendidos += 1
                atendimentos_guiche[i] += 1

                duracao = inicia_transacao()

                guiches[i] = duracao
                operacoes[i] = TRANSACOES[duracao]

                if duracao == 60:
                    saques += 1

                elif duracao == 90:
                    depositos += 1

                else:
                    pagamentos += 1

        # Atualiza os guichês ocupados
        for i in range(QUANTIDADE_GUICHES):

            if guiches[i] > 0:

                tempo_ocupado[i] += 1
                guiches[i] -= 1

                if guiches[i] == 0:
                    clientes_concluidos += 1
                    operacoes[i] = ""

        # Avança o cronômetro
        cronometro += 1

        # Atualiza a animação a cada 60 segundos simulados
        if animar and cronometro % 60 == 0:

            exibe(
                cronometro,
                guiches,
                operacoes,
                fila,
                clientes_recebidos,
                clientes_atendidos,
                tempo_total
            )

            sleep(0.05)

    # Calcula o tempo médio de espera
    if clientes_atendidos > 0:
        media = tempo_total / clientes_atendidos
    else:
        media = 0

    tempo_extra = max(0, cronometro - EXPEDIENTE)

    # Relatório final
    if animar:
        limpar_tela()

    print(CIANO + "=" * 50)
    print("       RELATÓRIO FINAL DE ATENDIMENTO")
    print("=" * 50 + RESET)

    print("\nCLIENTES")
    print("-" * 50)

    print("Clientes recebidos:", clientes_recebidos)
    print("Atendimentos iniciados:", clientes_atendidos)
    print("Atendimentos concluídos:", clientes_concluidos)
    print("Clientes restantes na fila:", fila.tamanho())

    print("\nTEMPOS DE ESPERA")
    print("-" * 50)

    print("Maior tamanho da fila:", maior_fila)
    print("Tempo total de espera:", tempo_total, "s")
    print(f"Tempo médio de espera: {media:.2f} s")
    print(f"Tempo médio em minutos: {media / 60:.2f}")
    print(f"Maior tempo de espera: {maior_espera / 60:.2f} min")

    print("\nTRANSAÇÕES REALIZADAS")
    print("-" * 50)

    print("Saques:", saques)
    print("Depósitos:", depositos)
    print("Pagamentos:", pagamentos)

    print("\nDESEMPENHO DOS GUICHÊS")
    print("-" * 50)

    for i in range(QUANTIDADE_GUICHES):

        ocupacao = (
            tempo_ocupado[i] / cronometro * 100
            if cronometro > 0 else 0
        )

        print(f"Guichê {i + 1}:")
        print(f"  Atendimentos: {atendimentos_guiche[i]}")
        print(f"  Taxa de ocupação: {ocupacao:.2f}%")

    print("\nEXPEDIENTE")
    print("-" * 50)

    print("Expediente previsto:", formatar_tempo(EXPEDIENTE))
    print("Tempo total:", formatar_tempo(cronometro))
    print("Tempo extra:", formatar_tempo(tempo_extra))

    print(VERDE + "\nTodos os atendimentos concluídos!" + RESET)
    print(CIANO + "=" * 50 + RESET)

    return {
        "clientes_recebidos": clientes_recebidos,
        "clientes_atendidos": clientes_atendidos,
        "clientes_concluidos": clientes_concluidos,
        "clientes_restantes": fila.tamanho(),
        "maior_fila": maior_fila,
        "maior_espera": maior_espera,
        "tempo_total": tempo_total,
        "media": media,
        "tempo_extra": tempo_extra,
        "saques": saques,
        "depositos": depositos,
        "pagamentos": pagamentos,
        "atendimentos_guiche": atendimentos_guiche
    }


def main():

    while True:

        simular()

        opcao = input(
            "\nENTER para repetir ou S para sair: "
        )

        if opcao.lower() == "s":
            break


if __name__ == "__main__":
    main()
