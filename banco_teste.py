
from banco import cliente_chegou
from banco import inicia_transacao
from banco import simular
from banco import EXPEDIENTE
from fila import Fila


def test_expediente():
    assert EXPEDIENTE == 14400


def test_cliente_chegou():
    resultado = cliente_chegou()

    assert isinstance(resultado, bool)


def test_tempo_transacao():

    for i in range(100):
        tempo = inicia_transacao()

        assert tempo in [60, 90, 120]


def test_ordem_atendimento():
    fila = Fila()

    fila.enfileirar(10)
    fila.enfileirar(20)
    fila.enfileirar(30)

    assert fila.desenfileirar() == 10
    assert fila.desenfileirar() == 20
    assert fila.desenfileirar() == 30


def test_tempo_espera():
    fila = Fila()

    fila.enfileirar(150)

    cronometro = 230

    espera = cronometro - fila.desenfileirar()

    assert espera == 80


def test_sem_clientes(monkeypatch, capsys):

    monkeypatch.setattr(
        "banco.cliente_chegou", lambda: False
    )

    simular()

    resultado = capsys.readouterr().out

    assert "Clientes recebidos: 0" in resultado
    assert "Atendimentos iniciados: 0" in resultado
    assert "Tempo médio de espera: 0.00 s" in resultado
