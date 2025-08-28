"""Modelo de dados para Viagem.

Este módulo contém a classe Viagem que representa uma viagem
no sistema de orçamento de viagem.
"""

from typing import List, Optional, Dict, Any
from config.database import db_config


class Viagem:
    """Classe que representa uma viagem no sistema."""

    def __init__(self, nome: str, destino: str, data: str, orcamento: float,
                 viagem_id: Optional[int] = None):
        """Inicializa uma nova viagem.

        Args:
            nome (str): Nome da viagem.
            destino (str): Destino da viagem.
            data (str): Data da viagem.
            orcamento (float): Orçamento planejado para a viagem.
            viagem_id (Optional[int]): ID da viagem (para viagens existentes).
        """
        self.id = viagem_id
        self.nome = nome
        self.destino = destino
        self.data = data
        self.orcamento = orcamento
        self.created_at = None

    def save(self) -> int:
        """Salva a viagem no banco de dados.

        Returns:
            int: ID da viagem salva.

        Raises:
            ValueError: Se os dados da viagem são inválidos.
        """
        self._validate()

        with db_config as conn:
            cursor = conn.cursor()

            if self.id is None:
                # Inserir nova viagem
                cursor.execute(
                    'INSERT INTO viagens (nome, destino, data, orcamento) '
                    'VALUES (?, ?, ?, ?)',
                    (self.nome, self.destino, self.data, self.orcamento)
                )
                self.id = cursor.lastrowid
            else:
                # Atualizar viagem existente
                cursor.execute(
                    'UPDATE viagens SET nome=?, destino=?, data=?, orcamento=? '
                    'WHERE id=?',
                    (self.nome, self.destino, self.data, self.orcamento, self.id)
                )

        return self.id

    def delete(self) -> bool:
        """Remove a viagem do banco de dados.

        Returns:
            bool: True se a viagem foi removida com sucesso.
        """
        if self.id is None:
            return False

        with db_config as conn:
            cursor = conn.cursor()
            cursor.execute(
                'DELETE FROM viagens WHERE id=?', (self.id,)
            )
            return cursor.rowcount > 0

    def _validate(self) -> None:
        """Valida os dados da viagem.

        Raises:
            ValueError: Se algum campo obrigatório está vazio ou inválido.
        """
        if not self.nome or len(self.nome.strip()) < 2:
            raise ValueError(
                "Nome da viagem deve ter pelo menos 2 caracteres"
            )

        if not self.destino or len(self.destino.strip()) < 2:
            raise ValueError(
                "Destino deve ter pelo menos 2 caracteres"
            )

        if not self.data or not self.data.strip():
            raise ValueError("Data da viagem é obrigatória")

        if self.orcamento <= 0:
            raise ValueError(
                "Orçamento deve ser maior que zero"
            )

    @classmethod
    def get_by_id(cls, viagem_id: int) -> Optional['Viagem']:
        """Busca uma viagem pelo ID.

        Args:
            viagem_id (int): ID da viagem.

        Returns:
            Optional[Viagem]: Viagem encontrada ou None.
        """
        with db_config as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT id, nome, destino, data, orcamento, created_at '
                'FROM viagens WHERE id=?',
                (viagem_id,)
            )
            row = cursor.fetchone()

            if row:
                viagem = cls(
                    nome=row['nome'],
                    destino=row['destino'],
                    data=row['data'],
                    orcamento=row['orcamento'],
                    viagem_id=row['id']
                )
                viagem.created_at = row['created_at']
                return viagem

        return None

    @classmethod
    def get_all(cls) -> List['Viagem']:
        """Retorna todas as viagens cadastradas.

        Returns:
            List[Viagem]: Lista de todas as viagens.
        """
        viagens = []

        with db_config as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT id, nome, destino, data, orcamento, created_at '
                'FROM viagens ORDER BY created_at DESC'
            )

            for row in cursor.fetchall():
                viagem = cls(
                    nome=row['nome'],
                    destino=row['destino'],
                    data=row['data'],
                    orcamento=row['orcamento'],
                    viagem_id=row['id']
                )
                viagem.created_at = row['created_at']
                viagens.append(viagem)

        return viagens

    def to_dict(self) -> Dict[str, Any]:
        """Converte a viagem para um dicionário.

        Returns:
            Dict[str, Any]: Dados da viagem em formato de dicionário.
        """
        return {
            'id': self.id,
            'nome': self.nome,
            'destino': self.destino,
            'data': self.data,
            'orcamento': self.orcamento,
            'created_at': self.created_at
        }

    def __str__(self) -> str:
        """Representação em string da viagem."""
        return f"Viagem(id={self.id}, nome='{self.nome}', destino='{self.destino}')"

    def __repr__(self) -> str:
        """Representação técnica da viagem."""
        return (f"Viagem(nome='{self.nome}', destino='{self.destino}', "
                f"data='{self.data}', orcamento={self.orcamento}, viagem_id={self.id})")
