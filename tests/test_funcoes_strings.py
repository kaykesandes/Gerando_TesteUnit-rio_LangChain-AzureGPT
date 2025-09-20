import pytest
from string_module import (
    inverter_string,
    contar_caracteres,
    eh_palindromo,
    capitalizar_palavras,
    remover_espacos_extras,
    extrair_numeros,
    validar_email,
    truncar_texto,
    contar_palavras,
    substituir_palavra,
)

# inverter_string
def test_inverter_string_normal():
    assert inverter_string("Python") == "nohtyP"
    assert inverter_string("abc") == "cba"

def test_inverter_string_empty():
    assert inverter_string("") == ""

def test_inverter_string_single_char():
    assert inverter_string("a") == "a"

def test_inverter_string_unicode():
    assert inverter_string("áéí") == "íéá"

# contar_caracteres
def test_contar_caracteres_normal():
    assert contar_caracteres("hello world", "l") == 3
    assert contar_caracteres("Python", "y") == 1

def test_contar_caracteres_not_found():
    assert contar_caracteres("abc", "z") == 0

def test_contar_caracteres_empty_text():
    assert contar_caracteres("", "a") == 0

def test_contar_caracteres_invalid_char_length():
    with pytest.raises(ValueError):
        contar_caracteres("abc", "")
    with pytest.raises(ValueError):
        contar_caracteres("abc", "ab")

def test_contar_caracteres_unicode():
    assert contar_caracteres("ááá", "á") == 3

# eh_palindromo
def test_eh_palindromo_true():
    assert eh_palindromo("arara") is True
    assert eh_palindromo("A man a plan a canal Panama") is True
    assert eh_palindromo("Aba") is True

def test_eh_palindromo_false():
    assert eh_palindromo("hello") is False
    assert eh_palindromo("Python") is False

def test_eh_palindromo_empty():
    assert eh_palindromo("") is True

def test_eh_palindromo_spaces_and_punctuation():
    assert eh_palindromo("A! b a") is True

# capitalizar_palavras
def test_capitalizar_palavras_normal():
    assert capitalizar_palavras("hello world") == "Hello World"
    assert capitalizar_palavras("python programming") == "Python Programming"

def test_capitalizar_palavras_mixed_case():
    assert capitalizar_palavras("pYtHoN PrOgRaMmInG") == "Python Programming"

def test_capitalizar_palavras_empty():
    assert capitalizar_palavras("") == ""

def test_capitalizar_palavras_spaces():
    assert capitalizar_palavras("   hello   world  ") == "Hello World"

def test_capitalizar_palavras_single_word():
    assert capitalizar_palavras("python") == "Python"

# remover_espacos_extras
def test_remover_espacos_extras_normal():
    assert remover_espacos_extras("hello    world") == "hello world"
    assert remover_espacos_extras("  Python   is   great  ") == "Python is great"

def test_remover_espacos_extras_empty():
    assert remover_espacos_extras("") == ""

def test_remover_espacos_extras_only_spaces():
    assert remover_espacos_extras("     ") == ""

def test_remover_espacos_extras_single_space():
    assert remover_espacos_extras("a b") == "a b"

# extrair_numeros
def test_extrair_numeros_normal():
    assert extrair_numeros("Tenho 25 anos e 3 gatos") == [25, 3]
    assert extrair_numeros("Python 3.9 version") == [3, 9]

def test_extrair_numeros_no_numbers():
    assert extrair_numeros("Sem números aqui") == []

def test_extrair_numeros_negative_numbers():
    # Não extrai negativos, apenas dígitos
    assert extrair_numeros("Valor -10 e 20") == [10, 20]

def test_extrair_numeros_empty():
    assert extrair_numeros("") == []

def test_extrair_numeros_large_numbers():
    assert extrair_numeros("Número 1234567890") == [1234567890]

# validar_email
@pytest.mark.parametrize("email", [
    "usuario@exemplo.com",
    "user.name+tag@domain.co.uk",
    "user_name@domain.com",
    "user123@sub.domain.com",
])
def test_validar_email_valid(email):
    assert validar_email(email) is True

@pytest.mark.parametrize("email", [
    "email_invalido",
    "user@domain",
    "user@.com",
    "@domain.com",
    "user@domain.c",
    "user@domain..com",
    "user@domain,com",
    "user@domain@domain.com",
    "",
])
def test_validar_email_invalid(email):
    assert validar_email(email) is False

def test_validar_email_edge_cases():
    assert validar_email("a@b.co") is True
    assert validar_email("a@b.c") is False

# truncar_texto
def test_truncar_texto_truncate():
    assert truncar_texto("Este é um texto longo", 10) == "Este é u..."
    assert truncar_texto("1234567890abcdef", 8, "--") == "12345678--"

def test_truncar_texto_no_truncate():
    assert truncar_texto("Texto curto", 20) == "Texto curto"
    assert truncar_texto("", 5) == ""

def test_truncar_texto_exact_limit():
    assert truncar_texto("12345", 5) == "12345"

def test_truncar_texto_limit_one():
    assert truncar_texto("abcdef", 1) == "a..."

def test_truncar_texto_limit_zero_or_negative():
    with pytest.raises(ValueError):
        truncar_texto("abc", 0)
    with pytest.raises(ValueError):
        truncar_texto("abc", -1)

def test_truncar_texto_custom_suffix():
    assert truncar_texto("abcdef", 3, "[cut]") == "abc[cut]"

# contar_palavras
def test_contar_palavras_normal():
    assert contar_palavras("Hello world") == 2
    assert contar_palavras("Python é uma linguagem incrível") == 5

def test_contar_palavras_empty():
    assert contar_palavras("") == 0
    assert contar_palavras("   ") == 0

def test_contar_palavras_single_word():
    assert contar_palavras("Python") == 1

def test_contar_palavras_multiple_spaces():
    assert contar_palavras("  Python   é   legal  ") == 3

def test_contar_palavras_punctuation():
    assert contar_palavras("Olá, mundo!") == 2

# substituir_palavra
def test_substituir_palavra_case_sensitive():
    assert substituir_palavra("Hello world", "world", "Python") == "Hello Python"
    assert substituir_palavra("Hello World", "world", "Python") == "Hello World"

def test_substituir_palavra_case_insensitive():
    assert substituir_palavra("Hello World", "world", "Python", False) == "Hello Python"
    assert substituir_palavra("world world WORLD", "world", "X", False) == "X X X"

def test_substituir_palavra_no_match():
    assert substituir_palavra("abc def", "xyz", "123") == "abc def"

def test_substituir_palavra_empty_text():
    assert substituir_palavra("", "a", "b") == ""

def test_substituir_palavra_empty_old_word():
    # Substituir palavra vazia insere palavra nova entre cada caractere
    assert substituir_palavra("abc", "", "X") == "aXbXcX"

def test_substituir_palavra_unicode():
    assert substituir_palavra("Olá mundo", "mundo", "Python") == "Olá Python"

def test_substituir_palavra_partial_word():
    # Não substitui substrings, apenas correspondências exatas
    assert substituir_palavra("worldly world", "world", "X") == "worldly X"
    assert substituir_palavra("worldly world", "world", "X", False) == "worldly X"