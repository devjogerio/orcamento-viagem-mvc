"""Módulo de configuração do banco de dados.

Este módulo contém as configurações e funções para inicialização
do banco de dados SQLite da aplicação de orçamento de viagem.
"""

import sqlite3
import os
from typing import Optional


class DatabaseConfig:
    """Classe para configuração e gerenciamento do banco de dados."""

    def __init__(self, db_name: str = 'orcamento_viagem.db'):
        """Inicializa a configuração do banco de dados.

        Args:
            db_name (str): Nome do arquivo do banco de dados.
        """
        self.db_name = db_name
        self.db_path = os.path.join(os.getcwd(), db_name)
        self._connection: Optional[sqlite3.Connection] = None

    def get_connection(self) -> sqlite3.Connection:
        """Retorna uma conexão com o banco de dados.

        Returns:
            sqlite3.Connection: Conexão ativa com o banco.
        """
        if self._connection is None:
            self._connection = sqlite3.connect(self.db_path)
            self._connection.row_factory = sqlite3.Row
        return self._connection

    def close_connection(self) -> None:
        """Fecha a conexão com o banco de dados."""
        if self._connection:
            self._connection.close()
            self._connection = None

    def initialize_database(self) -> None:
        """Inicializa as tabelas do banco de dados."""
        conn = self.get_connection()
        cursor = conn.cursor()

        # Tabela de viagens
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS viagens (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                destino TEXT NOT NULL,
                data TEXT NOT NULL,
                orcamento REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Tabela de despesas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS despesas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                viagem_id INTEGER NOT NULL,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(viagem_id) REFERENCES viagens(id) ON DELETE CASCADE
            )
        ''')

        conn.commit()

    def __enter__(self):
        """Context manager entry."""
        return self.get_connection()

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        if self._connection:
            if exc_type is None:
                self._connection.commit()
            else:
                self._connection.rollback()
            self.close_connection()


# Instância global da configuração do banco
db_config = DatabaseConfig()
