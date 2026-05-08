"""Módulo com funções matemáticas básicas."""


def add(a: float, b: float) -> float:
    """Soma dois números."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtrai dois números."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiplica dois números."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide dois números."""
    if b == 0:
        raise ValueError("Não é possível dividir por zero")
    return a / b
