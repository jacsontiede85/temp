# Projeto de Teste

Este é um projeto de exemplo com configuração de testes usando pytest.

## Estrutura do Projeto

```
.
├── src/
│   ├── __init__.py
│   └── calculator.py       # Módulo com funções matemáticas
├── tests/
│   ├── __init__.py
│   └── test_calculator.py  # Testes para o módulo calculator
├── requirements.txt         # Dependências do projeto
├── pytest.ini              # Configuração do pytest
└── README.md
```

## Instalação

Instale as dependências do projeto:

```bash
pip install -r requirements.txt
```

## Executando os Testes

Para rodar todos os testes:

```bash
pytest
```

Para rodar com cobertura de código:

```bash
pytest --cov=src --cov-report=html
```

Para rodar um arquivo de teste específico:

```bash
pytest tests/test_calculator.py
```

## Recursos

- ✅ Testes unitários com pytest
- ✅ Cobertura de código
- ✅ Relatórios HTML de cobertura
- ✅ Configuração pytest.ini personalizada
