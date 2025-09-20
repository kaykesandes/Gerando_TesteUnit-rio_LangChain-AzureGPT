"""
Funções de exemplo para demonstrar o Agente Gerador de Testes Unitários.
Este módulo contém funções simples que serão usadas para testar o agente.
"""

import math
from typing import List, Union


def soma(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    Soma dois números.
    
    Args:
        a: Primeiro número
        b: Segundo número
        
    Returns:
        A soma de a e b
        
    Examples:
        >>> soma(2, 3)
        5
        >>> soma(2.5, 1.5)
        4.0
    """
    return a + b


def subtracao(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    Subtrai dois números.
    
    Args:
        a: Primeiro número (minuendo)
        b: Segundo número (subtraendo)
        
    Returns:
        A subtração de a - b
        
    Examples:
        >>> subtracao(5, 3)
        2
        >>> subtracao(10.5, 2.5)
        8.0
    """
    return a - b


def divisao(a: Union[int, float], b: Union[int, float]) -> float:
    """
    Divide dois números.
    
    Args:
        a: Dividendo
        b: Divisor
        
    Returns:
        O resultado da divisão a / b
        
    Raises:
        ValueError: Se o divisor for zero
        TypeError: Se os argumentos não forem números
        
    Examples:
        >>> divisao(10, 2)
        5.0
        >>> divisao(7, 2)
        3.5
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Os argumentos devem ser números")
    
    if b == 0:
        raise ValueError("Divisão por zero não é permitida")
    
    return a / b


def multiplicacao(a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
    """
    Multiplica dois números.
    
    Args:
        a: Primeiro número
        b: Segundo número
        
    Returns:
        O produto de a * b
        
    Examples:
        >>> multiplicacao(3, 4)
        12
        >>> multiplicacao(2.5, 4)
        10.0
    """
    return a * b


def potencia(base: Union[int, float], expoente: Union[int, float]) -> Union[int, float]:
    """
    Calcula a potência de um número.
    
    Args:
        base: Número base
        expoente: Expoente
        
    Returns:
        O resultado de base elevado ao expoente
        
    Examples:
        >>> potencia(2, 3)
        8
        >>> potencia(4, 0.5)
        2.0
    """
    return base ** expoente


def raiz_quadrada(numero: Union[int, float]) -> float:
    """
    Calcula a raiz quadrada de um número.
    
    Args:
        numero: Número para calcular a raiz quadrada
        
    Returns:
        A raiz quadrada do número
        
    Raises:
        ValueError: Se o número for negativo
        
    Examples:
        >>> raiz_quadrada(9)
        3.0
        >>> raiz_quadrada(2)
        1.4142135623730951
    """
    if numero < 0:
        raise ValueError("Não é possível calcular raiz quadrada de número negativo")
    
    return math.sqrt(numero)


def fatorial(n: int) -> int:
    """
    Calcula o fatorial de um número.
    
    Args:
        n: Número inteiro não negativo
        
    Returns:
        O fatorial de n
        
    Raises:
        ValueError: Se n for negativo
        TypeError: Se n não for um inteiro
        
    Examples:
        >>> fatorial(5)
        120
        >>> fatorial(0)
        1
    """
    if not isinstance(n, int):
        raise TypeError("O argumento deve ser um número inteiro")
    
    if n < 0:
        raise ValueError("Não é possível calcular fatorial de número negativo")
    
    if n == 0 or n == 1:
        return 1
    
    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    
    return resultado


def eh_par(numero: int) -> bool:
    """
    Verifica se um número é par.
    
    Args:
        numero: Número inteiro para verificar
        
    Returns:
        True se o número for par, False caso contrário
        
    Examples:
        >>> eh_par(4)
        True
        >>> eh_par(3)
        False
    """
    return numero % 2 == 0


def eh_primo(numero: int) -> bool:
    """
    Verifica se um número é primo.
    
    Args:
        numero: Número inteiro para verificar
        
    Returns:
        True se o número for primo, False caso contrário
        
    Examples:
        >>> eh_primo(7)
        True
        >>> eh_primo(8)
        False
        >>> eh_primo(2)
        True
    """
    if numero < 2:
        return False
    
    if numero == 2:
        return True
    
    if numero % 2 == 0:
        return False
    
    for i in range(3, int(math.sqrt(numero)) + 1, 2):
        if numero % i == 0:
            return False
    
    return True


def media(numeros: List[Union[int, float]]) -> float:
    """
    Calcula a média aritmética de uma lista de números.
    
    Args:
        numeros: Lista de números
        
    Returns:
        A média aritmética dos números
        
    Raises:
        ValueError: Se a lista estiver vazia
        
    Examples:
        >>> media([1, 2, 3, 4, 5])
        3.0
        >>> media([10, 20])
        15.0
    """
    if not numeros:
        raise ValueError("A lista não pode estar vazia")
    
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    # Demonstração das funções
    print("=== Demonstração das Funções de Exemplo ===")
    print()
    
    print(f"soma(5, 3) = {soma(5, 3)}")
    print(f"subtracao(10, 4) = {subtracao(10, 4)}")
    print(f"multiplicacao(6, 7) = {multiplicacao(6, 7)}")
    print(f"divisao(15, 3) = {divisao(15, 3)}")
    print(f"potencia(2, 4) = {potencia(2, 4)}")
    print(f"raiz_quadrada(16) = {raiz_quadrada(16)}")
    print(f"fatorial(5) = {fatorial(5)}")
    print(f"eh_par(8) = {eh_par(8)}")
    print(f"eh_primo(17) = {eh_primo(17)}")
    print(f"media([1, 2, 3, 4, 5]) = {media([1, 2, 3, 4, 5])}")