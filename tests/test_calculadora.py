import pytest
from seu_modulo import soma, multiplica  # Substitua 'seu_modulo' pelo nome real do módulo

@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (1, 2, 3),
        (0, 0, 0),
        (-1, -2, -3),
        (1.5, 2.5, 4.0),
        (1_000_000_000, 2_000_000_000, 3_000_000_000),
        (-1_000_000_000, 1_000_000_000, 0),
    ]
)
def test_soma_sucesso(a, b, esperado):
    assert soma(a, b) == esperado

@pytest.mark.parametrize(
    "a, b, esperado",
    [
        (2, 3, 6),
        (0, 10, 0),
        (-2, 3, -6),
        (1.5, 2, 3.0),
        (1_000_000, 0, 0),
        (-1_000_000, -1_000_000, 1_000_000_000_000),
    ]
)
def test_multiplica_sucesso(a, b, esperado):
    assert multiplica(a, b) == esperado

@pytest.mark.parametrize(
    "a, b",
    [
        ("1", 2),
        (1, "2"),
        (None, 2),
        (1, None),
        ([1], 2),
        (1, {2}),
    ]
)
def test_soma_tipos_invalidos(a, b):
    with pytest.raises(TypeError):
        soma(a, b)

@pytest.mark.parametrize(
    "a, b",
    [
        ("1", 2),
        (1, "2"),
        (None, 2),
        (1, None),
        ([1], 2),
        (1, {2}),
    ]
)
def test_multiplica_tipos_invalidos(a, b):
    with pytest.raises(TypeError):
        multiplica(a, b)

def test_soma_valores_limite():
    import sys
    assert soma(sys.maxsize, 0) == sys.maxsize
    assert soma(-sys.maxsize, 0) == -sys.maxsize
    assert soma(sys.maxsize, -sys.maxsize) == 0

def test_multiplica_valores_limite():
    import sys
    assert multiplica(sys.maxsize, 1) == sys.maxsize
    assert multiplica(sys.maxsize, 0) == 0
    assert multiplica(-sys.maxsize, 1) == -sys.maxsize
    assert multiplica(sys.maxsize, -1) == -sys.maxsize
    assert multiplica(-sys.maxsize, -1) == sys.maxsize