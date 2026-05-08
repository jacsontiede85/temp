"""Testes para o módulo calculator."""

import pytest
from src.calculator import add, subtract, multiply, divide


class TestCalculator:
    """Testes para funções da calculadora."""

    def test_add(self):
        """Testa adição de números."""
        assert add(2, 3) == 5
        assert add(-1, 1) == 0
        assert add(0, 0) == 0

    def test_subtract(self):
        """Testa subtração de números."""
        assert subtract(5, 3) == 2
        assert subtract(1, 1) == 0
        assert subtract(0, 5) == -5

    def test_multiply(self):
        """Testa multiplicação de números."""
        assert multiply(2, 3) == 6
        assert multiply(-2, 3) == -6
        assert multiply(0, 5) == 0

    def test_divide(self):
        """Testa divisão de números."""
        assert divide(6, 2) == 3
        assert divide(5, 2) == 2.5
        assert divide(-6, 2) == -3

    def test_divide_by_zero(self):
        """Testa que divisão por zero levanta exceção."""
        with pytest.raises(ValueError, match="Não é possível dividir por zero"):
            divide(5, 0)
