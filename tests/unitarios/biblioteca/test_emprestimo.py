# ==============================================================================
# PROVA PRATICA DE QTS (4 BIMESTRE): DESENVOLVIMENTO GUIADO POR TESTES (TDD)
#
# Ciclo 1: Escreva primeiro os testes para as regras base de dias de atraso
#          (Fase Red), implemente a funcao em app/biblioteca/emprestimo.py
#          (Fase Green) e refatore com constantes (Fase Refactor).
#
# Ciclo 2: Adicione os novos testes para os descontos por perfil_leitor e
#          teto maximo de 60.0 reais (Fase Novo Red), implemente a regra
#          (Fase Novo Green) e refatore com dicionario (Fase Novo Refactor).
# ==============================================================================

import pytest 
from app.biblioteca.emprestimo import calcular_multa_atraso

@pytest.mark.parametrize(
    "dias_atraso, perfil_leitor, multa_esperada",
    [
        (-1, "aluno", 0.0),
        (0, "aluno", 0.0),
        (1, "aluno", 1.5),
        (7, "aluno", 10.5),
        (8, "aluno", 29.0),
        (10, "aluno", 35.0),

        (3, "professor", 2.25),
        (7, "PROfeSSOR", 5.25),
        (19, "profesaor", 60.0),
        (2, "FUNCIONARIO", 2.4),
        (8, "funcionario", 23.2),
    ]
)
def test_calcular_multa_atraso(dias_atraso, perfil_leitor, multa_esperada):
    resultado = calcular_multa_atraso(dias_atraso, perfil_leitor)
    assert resultado == multa_esperada