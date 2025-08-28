# Aplicação de Orçamento de Viagem

Uma aplicação desktop para gerenciar orçamentos de viagem, desenvolvida em Python com Tkinter seguindo o padrão arquitetural MVC (Model-View-Controller).

## Funcionalidades

- ✅ Cadastro de viagens com nome, destino, data e orçamento
- ✅ Cadastro de despesas por viagem
- ✅ Visualização de lista de viagens
- ✅ Visualização de despesas por viagem selecionada
- ✅ Cálculo automático de gastos e saldo restante
- ✅ Persistência de dados em banco SQLite
- ✅ Interface gráfica intuitiva
- ✅ Arquitetura MVC bem estruturada
- ✅ Código seguindo padrões PEP-8

## Como Executar

### Opção 1: Usando o script run.sh (Recomendado)
```bash
./run.sh
```

### Opção 2: Comando direto
```bash
python3 main.py
```

## Solução para Problema do Tkinter no macOS

Se você encontrar o erro `ModuleNotFoundError: No module named '_tkinter'`, siga estes passos:

1. **Instale o python-tk via Homebrew:**
   ```bash
   brew install python-tk
   ```

2. **Use o Python do Homebrew:**
   ```bash
   /opt/homebrew/bin/python3 main.py
   ```

3. **Configure seu PATH (opcional):**
   ```bash
   export PATH="/opt/homebrew/bin:$PATH"
   ```

## Arquitetura do Projeto

O projeto segue o padrão **MVC (Model-View-Controller)** para uma melhor organização e manutenibilidade:

```
app-tkinter/
├── main.py                    # Ponto de entrada da aplicação
├── config/                    # Configurações
│   ├── __init__.py
│   └── database.py           # Configuração do banco de dados
├── models/                    # Modelos de dados (Model)
│   ├── __init__.py
│   ├── viagem.py             # Classe Viagem
│   └── despesa.py            # Classe Despesa
├── views/                     # Interface gráfica (View)
│   ├── __init__.py
│   └── main_view.py          # Interface principal Tkinter
├── controllers/               # Controladores (Controller)
│   ├── __init__.py
│   └── main_controller.py    # Controlador principal
├── run.sh                     # Script para executar a aplicação
├── README.md                 # Este arquivo
├── orcamento_viagem.py       # Versão original (mantida para referência)
└── orcamento_viagem.db       # Banco de dados SQLite
```

### Componentes da Arquitetura

- **Model** (`models/`): Classes que representam os dados e regras de negócio
  - `Viagem`: Gerencia dados de viagens
  - `Despesa`: Gerencia dados de despesas

- **View** (`views/`): Interface gráfica usando Tkinter
  - `MainView`: Interface principal da aplicação

- **Controller** (`controllers/`): Coordena a comunicação entre Model e View
  - `MainController`: Gerencia a lógica da aplicação

- **Config** (`config/`): Configurações da aplicação
  - `DatabaseConfig`: Gerenciamento do banco de dados SQLite

## Requisitos

- Python 3.6+
- Tkinter (incluído na maioria das instalações Python)
- SQLite3 (incluído no Python)

## Banco de Dados

A aplicação utiliza SQLite para persistência de dados com as seguintes tabelas:

### Tabela `viagens`
- `id` (INTEGER PRIMARY KEY)
- `nome` (TEXT NOT NULL)
- `destino` (TEXT NOT NULL)
- `data` (TEXT NOT NULL)
- `orcamento` (REAL NOT NULL)
- `created_at` (TIMESTAMP DEFAULT CURRENT_TIMESTAMP)

### Tabela `despesas`
- `id` (INTEGER PRIMARY KEY)
- `viagem_id` (INTEGER FOREIGN KEY)
- `descricao` (TEXT NOT NULL)
- `valor` (REAL NOT NULL)
- `created_at` (TIMESTAMP DEFAULT CURRENT_TIMESTAMP)

## Padrões de Código

- ✅ **PEP-8**: Código formatado seguindo as diretrizes do PEP-8
- ✅ **Type Hints**: Uso de anotações de tipo para melhor legibilidade
- ✅ **Docstrings**: Documentação completa de classes e métodos
- ✅ **Separação de Responsabilidades**: Cada componente tem uma responsabilidade específica

## Status

✅ **Funcionando perfeitamente!** A aplicação foi reestruturada seguindo o padrão MVC, com código limpo e bem documentado.