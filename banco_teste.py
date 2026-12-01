
import pytest
import banco

from banco import cliente_chegou
from banco import inicia_transacao
from banco import simular
from banco import formatar_tempo
from banco import EXPEDIENTE
from fila import Fila


@pytest.fixture
def resultado(monkeypatch):
    """ Cria uma simulação controlada com 4 clientes """

    monkeypatch.setattr(banco, "EXPEDIENTE", 4)

    monkeypatch.setattr(
        banco, "cliente_chegou", lambda: True
    )

    monkeypatch.setattr(
        banco, "inicia_transacao", lambda: 60
    )

    return simular(animar=False)


# TESTE 01
def test_expediente():
    assert EXPEDIENTE == 14400


# TESTE 02
def test_cliente_chegou():
    resultado = cliente_chegou()

    assert isinstance(resultado, bool)


# TESTE 03
def test_probabilidade_chegada(monkeypatch):

    def sorteio(n):
        assert n == 30
        return 0

    monkeypatch.setattr(banco, "randrange", sorteio)

    assert cliente_chegou() is True

    monkeypatch.setattr(
        banco, "randrange", lambda n: 29
    )

    assert cliente_chegou() is False


# TESTE 04
def test_tempo_transacao(monkeypatch):

    for codigo, duracao in enumerate([60, 90, 120]):

        monkeypatch.setattr(
            banco, "randrange", lambda n: codigo
        )

        assert inicia_transacao() == duracao


# TESTE 05
def test_ordem_atendimento():

    fila = Fila()

    fila.enfileirar(10)
    fila.enfileirar(20)
    fila.enfileirar(30)

    assert fila.desenfileirar() == 10
    assert fila.desenfileirar() == 20
    assert fila.desenfileirar() == 30


# TESTE 06
def test_tempo_espera():

    fila = Fila()

    fila.enfileirar(150)

    cronometro = 230

    espera = cronometro - fila.desenfileirar()

    assert espera == 80


# TESTE 07
def test_formatar_tempo():

    assert formatar_tempo(0) == "00:00:00"
    assert formatar_tempo(60) == "00:01:00"
    assert formatar_tempo(3600) == "01:00:00"
    assert formatar_tempo(3661) == "01:01:01"
    assert formatar_tempo(14400) == "04:00:00"


# TESTE 08
def test_sem_clientes(monkeypatch, capsys):

    monkeypatch.setattr(
        banco, "cliente_chegou", lambda: False
    )

    dados = simular(animar=False)

    saida = capsys.readouterr().out

    assert dados["clientes_recebidos"] == 0
    assert dados["clientes_atendidos"] == 0
    assert dados["clientes_concluidos"] == 0
    assert dados["media"] == 0
    assert dados["tempo_extra"] == 0

    assert "Clientes recebidos: 0" in saida
    assert "Atendimentos iniciados: 0" in saida
    assert "Tempo médio de espera: 0.00 s" in saida


# TESTE 09
def test_clientes_recebidos(resultado):

    assert resultado["clientes_recebidos"] == 4


# TESTE 10
def test_clientes_atendidos(resultado):

    assert resultado["clientes_atendidos"] == 4


# TESTE 11
def test_clientes_concluidos(resultado):

    assert resultado["clientes_concluidos"] == 4


# TESTE 12
def test_fila_vazia(resultado):

    assert resultado["clientes_restantes"] == 0


# TESTE 13
def test_maior_fila(resultado):

    assert resultado["maior_fila"] == 1


# TESTE 14
def test_tempo_total_espera(resultado):

    assert resultado["tempo_total"] == 57


# TESTE 15
def test_tempo_medio_espera(resultado):

    assert resultado["media"] == pytest.approx(14.25)


# TESTE 16
def test_maior_tempo_espera(resultado):

    assert resultado["maior_espera"] == 57


# TESTE 17
def test_contagem_transacoes(resultado):

    assert resultado["saques"] == 4
    assert resultado["depositos"] == 0
    assert resultado["pagamentos"] == 0


# TESTE 18
def test_atendimentos_guiches(resultado):

    assert resultado["atendimentos_guiche"] == [2, 1, 1]

    assert sum(
        resultado["atendimentos_guiche"]
    ) == resultado["clientes_atendidos"]


# TESTE 19
def test_tempo_extra(resultado):

    assert resultado["tempo_extra"] == 116


# TESTE 20
def test_bloqueio_novas_chegadas(monkeypatch):

    chamadas = []

    def chegada():
        chamadas.append(1)
        return True

    monkeypatch.setattr(banco, "EXPEDIENTE", 4)

    monkeypatch.setattr(
        banco, "cliente_chegou", chegada
    )

    monkeypatch.setattr(
        banco, "inicia_transacao", lambda: 60
    )

    dados = simular(animar=False)

    assert len(chamadas) == 4
    assert dados["clientes_recebidos"] == 4
    assert dados["clientes_concluidos"] == 4
    assert dados["tempo_extra"] > 0
