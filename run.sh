#!/bin/bash

# Script para executar a aplicação de orçamento de viagem
# Resolve o problema do Tkinter no macOS usando o Python do Homebrew
# Versão atualizada para a arquitetura MVC

echo "Iniciando aplicação de orçamento de viagem (MVC)..."

# Tenta usar o Python do Homebrew primeiro (tem suporte ao Tkinter)
if command -v /opt/homebrew/bin/python3 &> /dev/null; then
    echo "Usando Python do Homebrew..."
    /opt/homebrew/bin/python3 main.py
elif command -v /usr/local/bin/python3 &> /dev/null; then
    echo "Usando Python do Homebrew (Intel)..."
    /usr/local/bin/python3 main.py
else
    echo "Tentando usar Python padrão do sistema..."
    python3 main.py
fi