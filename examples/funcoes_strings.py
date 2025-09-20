"""
Funções de manipulação de strings para demonstrar o Agente Gerador de Testes Unitários.
Este módulo contém funções que trabalham com strings e texto.
"""

import re
from typing import List, Optional


def inverter_string(texto: str) -> str:
    """
    Inverte uma string.
    
    Args:
        texto: String a ser invertida
        
    Returns:
        String invertida
        
    Examples:
        >>> inverter_string("hello")
        'olleh'
        >>> inverter_string("Python")
        'nohtyP'
    """
    return texto[::-1]


def contar_caracteres(texto: str, caractere: str) -> int:
    """
    Conta quantas vezes um caractere aparece em uma string.
    
    Args:
        texto: String onde buscar
        caractere: Caractere a ser contado
        
    Returns:
        Número de ocorrências do caractere
        
    Raises:
        ValueError: Se o caractere não for uma string de um único caractere
        
    Examples:
        >>> contar_caracteres("hello world", "l")
        3
        >>> contar_caracteres("Python", "y")
        1
    """
    if len(caractere) != 1:
        raise ValueError("O caractere deve ter exatamente um caractere")
    
    return texto.count(caractere)


def eh_palindromo(texto: str) -> bool:
    """
    Verifica se uma string é um palíndromo (ignora espaços e maiúsculas).
    
    Args:
        texto: String para verificar
        
    Returns:
        True se for palíndromo, False caso contrário
        
    Examples:
        >>> eh_palindromo("arara")
        True
        >>> eh_palindromo("A man a plan a canal Panama")
        True
        >>> eh_palindromo("hello")
        False
    """
    # Remove espaços e converte para minúsculas
    texto_limpo = re.sub(r'[^a-zA-Z]', '', texto.lower())
    return texto_limpo == texto_limpo[::-1]


def capitalizar_palavras(texto: str) -> str:
    """
    Capitaliza a primeira letra de cada palavra.
    
    Args:
        texto: String para capitalizar
        
    Returns:
        String com palavras capitalizadas
        
    Examples:
        >>> capitalizar_palavras("hello world")
        'Hello World'
        >>> capitalizar_palavras("python programming")
        'Python Programming'
    """
    return ' '.join(palavra.capitalize() for palavra in texto.split())


def remover_espacos_extras(texto: str) -> str:
    """
    Remove espaços extras de uma string (múltiplos espaços consecutivos).
    
    Args:
        texto: String para limpar
        
    Returns:
        String com espaços normalizados
        
    Examples:
        >>> remover_espacos_extras("hello    world")
        'hello world'
        >>> remover_espacos_extras("  Python   is   great  ")
        'Python is great'
    """
    return ' '.join(texto.split())


def extrair_numeros(texto: str) -> List[int]:
    """
    Extrai todos os números inteiros de uma string.
    
    Args:
        texto: String para extrair números
        
    Returns:
        Lista de números encontrados
        
    Examples:
        >>> extrair_numeros("Tenho 25 anos e 3 gatos")
        [25, 3]
        >>> extrair_numeros("Python 3.9 version")
        [3, 9]
    """
    numeros = re.findall(r'\d+', texto)
    return [int(num) for num in numeros]


def validar_email(email: str) -> bool:
    """
    Valida se uma string é um email válido usando regex simples.
    
    Args:
        email: String do email para validar
        
    Returns:
        True se for um email válido, False caso contrário
        
    Examples:
        >>> validar_email("usuario@exemplo.com")
        True
        >>> validar_email("email_invalido")
        False
    """
    padrao = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(padrao, email))


def truncar_texto(texto: str, limite: int, sufixo: str = "...") -> str:
    """
    Trunca um texto até um limite de caracteres e adiciona um sufixo.
    
    Args:
        texto: Texto para truncar
        limite: Número máximo de caracteres
        sufixo: Sufixo a ser adicionado (padrão: "...")
        
    Returns:
        Texto truncado com sufixo se necessário
        
    Raises:
        ValueError: Se o limite for menor que 1
        
    Examples:
        >>> truncar_texto("Este é um texto longo", 10)
        'Este é u...'
        >>> truncar_texto("Texto curto", 20)
        'Texto curto'
    """
    if limite < 1:
        raise ValueError("O limite deve ser pelo menos 1")
    
    if len(texto) <= limite:
        return texto
    
    return texto[:limite] + sufixo


def contar_palavras(texto: str) -> int:
    """
    Conta o número de palavras em uma string.
    
    Args:
        texto: String para contar palavras
        
    Returns:
        Número de palavras
        
    Examples:
        >>> contar_palavras("Hello world")
        2
        >>> contar_palavras("Python é uma linguagem incrível")
        5
    """
    if not texto.strip():
        return 0
    
    return len(texto.split())


def substituir_palavra(texto: str, palavra_antiga: str, palavra_nova: str, 
                      case_sensitive: bool = True) -> str:
    """
    Substitui todas as ocorrências de uma palavra por outra.
    
    Args:
        texto: Texto original
        palavra_antiga: Palavra a ser substituída
        palavra_nova: Palavra substituta
        case_sensitive: Se deve considerar maiúsculas/minúsculas
        
    Returns:
        Texto com substituições feitas
        
    Examples:
        >>> substituir_palavra("Hello world", "world", "Python")
        'Hello Python'
        >>> substituir_palavra("Hello World", "world", "Python", False)
        'Hello Python'
    """
    if case_sensitive:
        return texto.replace(palavra_antiga, palavra_nova)
    else:
        # Substituição case-insensitive usando regex
        padrao = re.compile(re.escape(palavra_antiga), re.IGNORECASE)
        return padrao.sub(palavra_nova, texto)


if __name__ == "__main__":
    # Demonstração das funções
    print("=== Demonstração das Funções de String ===")
    print()
    
    print(f'inverter_string("Python") = {inverter_string("Python")}')
    print(f'contar_caracteres("hello", "l") = {contar_caracteres("hello", "l")}')
    print(f'eh_palindromo("arara") = {eh_palindromo("arara")}')
    print(f'capitalizar_palavras("hello world") = {capitalizar_palavras("hello world")}')
    print(f'remover_espacos_extras("  hello    world  ") = "{remover_espacos_extras("  hello    world  ")}"')
    print(f'extrair_numeros("Tenho 25 anos") = {extrair_numeros("Tenho 25 anos")}')
    print(f'validar_email("test@example.com") = {validar_email("test@example.com")}')
    print(f'truncar_texto("Texto muito longo", 10) = "{truncar_texto("Texto muito longo", 10)}"')
    print(f'contar_palavras("Hello world Python") = {contar_palavras("Hello world Python")}')
    print(f'substituir_palavra("Hello world", "world", "Python") = "{substituir_palavra("Hello world", "world", "Python")}"')