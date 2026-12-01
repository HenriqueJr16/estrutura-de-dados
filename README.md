
# Estruturas de Dados em Python

## Sobre o projeto

Projeto acadêmico desenvolvido durante a disciplina de Estrutura de Dados, do curso de Tecnologia em Análise e Desenvolvimento de Sistemas (ADS) do Instituto Federal do Piauí (IFPI).

O objetivo é aplicar conceitos de estruturas de dados na resolução de problemas práticos, utilizando a linguagem Python.

## Tecnologias utilizadas

- Python
- Programação Orientada a Objetos (POO)
- Pytest
- Git e GitHub
- Visual Studio Code

## Estruturas de dados implementadas

- Listas
- Listas ligadas
- Nós
- Pilhas (LIFO)
- Filas (FIFO)

## Projetos desenvolvidos

### 1. Labirinto — V2.0

Simulação de busca da saída de um labirinto utilizando pilhas e a técnica de backtracking (retrocesso).

Funcionalidades:

- Geração aleatória de labirintos 15x15.
- Busca automática da saída.
- Visualização do deslocamento do rato.
- Identificação de caminhos visitados e becos.
- Retrocesso utilizando pilha.
- Interface colorida no terminal.
- Contagem de movimentos e retrocessos.
- Quantidade de posições exploradas.
- Tamanho do caminho final.
- Tempo de execução da busca.

### 2. Simulação Bancária — V2.0

Simulação de atendimento bancário utilizando uma fila FIFO e três guichês de atendimento.

Características:

- Expediente de quatro horas.
- Chegada aleatória de clientes.
- Distribuição automática dos atendimentos.
- Atendimento por ordem de chegada.
- Conclusão dos atendimentos após o encerramento do expediente.

Tipos de transações:

| Transação | Duração |
|-----------|---------|
| Saque | 60 segundos |
| Depósito | 90 segundos |
| Pagamento | 120 segundos |

O sistema apresenta um relatório contendo:

- Total de clientes recebidos.
- Atendimentos iniciados e concluídos.
- Maior tamanho da fila.
- Tempo médio e máximo de espera.
- Quantidade de transações realizadas.
- Taxa de ocupação dos guichês.
- Tempo extra de expediente.

## Organização dos arquivos

    estrutura-de-dados/
    ├── banco.py
    ├── banco_teste.py
    ├── fila.py
    ├── labirinto.py
    ├── lista.py
    ├── listaligada.py
    ├── no.py
    ├── pilha.py
    ├── testelabirinto.py
    ├── testelistaligada.py
    ├── requirements.txt
    ├── README.md
    └── .gitignore

## Como executar

Clone o repositório:

    git clone https://github.com/HenriqueJr16/estrutura-de-dados.git

Acesse a pasta:

    cd estrutura-de-dados

Instale as dependências:

    python -m pip install -r requirements.txt

Execute o labirinto:

    python labirinto.py

Execute a simulação bancária:

    python banco.py

## Testes automatizados

Os testes foram desenvolvidos utilizando Pytest.

Para executar os testes:

    python -m pytest banco_teste.py testelabirinto.py testelistaligada.py -v

Última validação: 01/12/2026.

- Testes executados: 48
- Testes aprovados: 48
- Falhas: 0
- Taxa de aprovação: 100%
- Tempo de execução registrado: 0,16 segundos

## Histórico de versões

### V1.0

- Implementação inicial das estruturas de dados.
- Algoritmo de busca do labirinto.
- Simulação básica de atendimento bancário.

### V2.0

- Melhorias na interface do terminal.
- Ampliação dos indicadores de desempenho.
- Relatórios detalhados.
- Melhorias no encerramento da simulação bancária.
- Ampliação e validação dos testes automatizados.

## Referência bibliográfica

Livro: Estruturas de Dados Fundamentais.

- Seção 4.3 — Resolução de Problemas por Tentativa e Erro.
- Seção 6.2 — Simulação de Atendimento Bancário.

## Autor

Henrique Manoel do Nascimento Junior

Estudante de Análise e Desenvolvimento de Sistemas — IFPI.

GitHub: https://github.com/HenriqueJr16

Projeto desenvolvido para fins acadêmicos e aprimoramento dos conhecimentos em programação e estruturas de dados.
