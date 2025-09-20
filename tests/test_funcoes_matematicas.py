import pytest
import math
import sys
import os

# Adicionar o diretório examples ao path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'examples'))

from funcoes_matematicas import (
    soma,
    subtracao,
    divisao,
    multiplicacao,
    potencia,
    raiz_quadrada,
    fatorial,
    eh_par,
    eh_primo,
    media,
)

# =========================
# Testes para soma
# =========================

@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (2, 3, 5),
        (2.5, 1.5, 4.0),
        (-1, 1, 0),
        (0, 0, 0),
        (-5, -7, -12),
        (1e10, 1e10, 2e10),
    ]
)
def test_soma_sucesso(a, b, esperado):
    assert soma(a, b) == esperado

# =========================
# Testes para subtracao
# =========================

@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (5, 3, 2),
        (10.5, 2.5, 8.0),
        (0, 0, 0),
        (-5, -5, 0),
        (-5, 5, -10),
        (1e10, 1e9, 9e9),
    ]
)
def test_subtracao_sucesso(a, b, esperado):
    assert subtracao(a, b) == esperado

# =========================
# Testes para divisao
# =========================

@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (10, 2, 5.0),
        (7, 2, 3.5),
        (0, 1, 0.0),
        (-10, 2, -5.0),
        (10, -2, -5.0),
        (1e10, 2, 5e9),
    ]
)
def test_divisao_sucesso(a, b, esperado):
    assert divisao(a, b) == esperado

@pytest.mark.parametrize(
    "a, b",
    [
        (1, 0),
        (0, 0),
        (-5, 0),
    ]
)
def test_divisao_por_zero(a, b):
    with pytest.raises(ValueError, match="Divisão por zero não é permitida"):
        divisao(a, b)

@pytest.mark.parametrize(
    "a, b",
    [
        ("10", 2),
        (10, "2"),
        (None, 2),
        (10, None),
        ([1], 2),
        (10, {}),
    ]
)
def test_divisao_tipo_invalido(a, b):
    with pytest.raises(TypeError, match="Os argumentos devem ser números"):
        divisao(a, b)

# =========================
# Testes para multiplicacao
# =========================

@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (3, 4, 12),
        (2.5, 4, 10.0),
        (0, 100, 0),
        (-2, 3, -6),
        (-2, -3, 6),
        (1e5, 1e5, 1e10),
    ]
)
def test_multiplicacao_sucesso(a, b, esperado):
    assert multiplicacao(a, b) == esperado

# =========================
# Testes para potencia
# =========================

@pytest.mark.parametrize(
    "base, expoente, esperado",
    [
        (2, 3, 8),
        (4, 0.5, 2.0),
        (5, 0, 1),
        (0, 5, 0),
        (2, -2, 0.25),
        (-2, 3, -8),
        (-2, 2, 4),
    ]
)
def test_potencia_sucesso(base, expoente, esperado):
    assert potencia(base, expoente) == esperado

# =========================
# Testes para raiz_quadrada
# =========================

@pytest.mark.parametrize(
    "numero, esperado",
    [
        (9, 3.0),
        (2, math.sqrt(2)),
        (0, 0.0),
        (1, 1.0),
        (1e6, 1e3),
    ]
)
def test_raiz_quadrada_sucesso(numero, esperado):
    assert math.isclose(raiz_quadrada(numero), esperado, rel_tol=1e-9)

@pytest.mark.parametrize(
    "numero",
    [
        -1,
        -100,
        -0.0001,
    ]
)
def test_raiz_quadrada_negativo(numero):
    with pytest.raises(ValueError, match="Não é possível calcular raiz quadrada de número negativo"):
        raiz_quadrada(numero)

# =========================
# Testes para fatorial
# =========================

@pytest.mark.parametrize(
    "n, esperado",
    [
        (5, 120),
        (0, 1),
        (1, 1),
        (3, 6),
        (10, 3628800),
    ]
)
def test_fatorial_sucesso(n, esperado):
    assert fatorial(n) == esperado

@pytest.mark.parametrize(
    "n",
    [
        -1,
        -10,
    ]
)
def test_fatorial_negativo(n):
    with pytest.raises(ValueError, match="Não é possível calcular fatorial de número negativo"):
        fatorial(n)

@pytest.mark.parametrize(
    "n",
    [
        2.5,
        "5",
        None,
        [1],
        {},
    ]
)
def test_fatorial_tipo_invalido(n):
    with pytest.raises(TypeError, match="O argumento deve ser um número inteiro"):
        fatorial(n)

# =========================
# Testes para eh_par
# =========================

@pytest.mark.parametrize(
    "numero, esperado",
    [
        (4, True),
        (3, False),
        (0, True),
        (-2, True),
        (-3, False),
        (1_000_000, True),
    ]
)
def test_eh_par(numero, esperado):
    assert eh_par(numero) == esperado

# =========================
# Testes para eh_primo
# =========================

@pytest.mark.parametrize(
    "numero, esperado",
    [
        (7, True),
        (8, False),
        (2, True),
        (1, False),
        (0, False),
        (-5, False),
        (17, True),
        (19, True),
        (20, False),
        (97, True),
        (100, False),
        (7919, True),  # número primo grande
    ]
)
def test_eh_primo(numero, esperado):
    assert eh_primo(numero) == esperado

# =========================
# Testes para media
# =========================

@pytest.mark.parametrize(
    "numeros, esperado",
    [
        ([1, 2, 3, 4, 5], 3.0),
        ([10, 20], 15.0),
        ([0, 0, 0], 0.0),
        ([1.5, 2.5, 3.5], 2.5),
        ([100], 100.0),
        ([-1, 1], 0.0),
    ]
)
def test_media_sucesso(numeros, esperado):
    assert media(numeros) == esperado

def test_media_lista_vazia():
    with pytest.raises(ValueError, match="A lista não pode estar vazia"):
        media([])

# =========================
# Testes de limites/extremos adicionais
# =========================

def test_soma_valores_extremos():
    assert soma(1e308, 1e308) == float('inf')

def test_subtracao_valores_extremos():
    assert subtracao(-1e308, 1e308) == -2e308 or math.isinf(subtracao(-1e308, 1e308))

def test_multiplicacao_zero():
    assert multiplicacao(0, 123456789) == 0

def test_potencia_zero_zero():
    # 0 ** 0 is 1 in Python
    assert potencia(0, 0) == 1

def test_potencia_negativo_expoente_par():
    assert potencia(-2, 4) == 16

def test_potencia_negativo_expoente_impar():
    assert potencia(-2, 3) == -8

def test_raiz_quadrada_zero():
    assert raiz_quadrada(0) == 0.0

def test_fatorial_grande():
    # Testa se retorna sem erro para valor grande (mas não muito grande para evitar lentidão)
    assert fatorial(20) == 2432902008176640000

def test_eh_par_limite():
    assert eh_par(2**31 - 1) is False
    assert eh_par(2**31 - 2) is True

def test_eh_primo_grande():
    assert eh_primo(104729) is True  # 10000º primo

def test_media_numeros_grandes():
    numeros = [1e10, 1e10, 1e10]