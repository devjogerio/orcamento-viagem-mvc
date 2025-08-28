"""Modelo de dados para Despesa.

Este módulo contém a classe Despesa que representa uma despesa
associada a uma viagem no sistema de orçamento.
"""

from typing import List, Optional, Dict, Any
from config.database import db_config


class Despesa:
    """Classe que representa uma despesa de viagem."""

    def __init__(self, viagem_id: int, descricao: str, valor: float,
                 despesa_id: Optional[int] = None):
        """Inicializa uma nova despesa.

        Args:
            viagem_id (int): ID da viagem associada.
            descricao (str): Descrição da despesa.
            valor (float): Valor da despesa.
            despesa_id (Optional[int]): ID da despesa (para despesas existentes).
        """
        self.id = despesa_id
        self.viagem_id = viagem_id
        self.descricao = descricao
        self.valor = valor
        self.created_at = None

    def save(self) -> int:
        """Salva a despesa no banco de dados.

        Returns:
            int: ID da despesa salva.

        Raises:
            ValueError: Se os dados da despesa são inválidos.
        """
        self._validate()

        with db_config as conn:
            cursor = conn.cursor()

            if self.id is None:
                # Inserir nova despesa
                cursor.execute(
                    'INSERT INTO despesas (viagem_id, descricao, valor) '
                    'VALUES (?, ?, ?)',
                    (self.viagem_id, self.descricao, self.valor)
                )
                self.id = cursor.lastrowid
            else:
                # Atualizar despesa existente
                cursor.execute(
                    'UPDATE despesas SET descricao=?, valor=? WHERE id=?',
                    (self.descricao, self.valor, self.id)
                )

        return self.id

    def delete(self) -> bool:
        """Remove a despesa do banco de dados.

        Returns:
            bool: True se a despesa foi removida com sucesso.
        """
        if self.id is None:
            return False

        with db_config as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM despesas WHERE id=?', (self.id,))
            return cursor.rowcount > 0

    def _validate(self) -> None:
        """Valida os dados da despesa.

        Raises:
            ValueError: Se algum campo obrigatório está vazio ou inválido.
        """
        if not self.descricao or not self.descricao.strip():
            raise ValueError("Descrição da despesa é obrigatória")

        if self.valor <= 0:
            raise ValueError(
                "Valor da despesa deve ser maior que zero"
            )

        if not isinstance(self.viagem_id, int) or self.viagem_id <= 0:
            raise ValueError(
                "ID da viagem deve ser um número inteiro positivo"
            )

    @classmethod
    def get_by_id(cls, despesa_id: int) -> Optional['Despesa']:
        """Busca uma despesa pelo ID.

        Args:
            despesa_id (int): ID da despesa.

        Returns:
            Optional[Despesa]: Despesa encontrada ou None.
        """
        with db_config as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT id, viagem_id, descricao, valor, created_at FROM despesas '
                'WHERE id=?',
                (despesa_id,)
            )
            row = cursor.fetchone()

            if row:
                despesa = cls(
                    viagem_id=row['viagem_id'],
                    descricao=row['descricao'],
                    valor=row['valor'],
                    despesa_id=row['id']
                )
                despesa.created_at = row['created_at']
                return despesa

        return None

    @classmethod
    def get_by_viagem(cls, viagem_id: int) -> List['Despesa']:
        """Retorna todas as despesas de uma viagem específica.

        Args:
            viagem_id (int): ID da viagem.

        Returns:
            List[Despesa]: Lista de despesas da viagem.
        """
        despesas = []

        with db_config as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT id, viagem_id, descricao, valor, created_at FROM despesas '
                'WHERE viagem_id=? ORDER BY created_at DESC',
                (viagem_id,)
            )

            for row in cursor.fetchall():
                despesa = cls(
                    viagem_id=row['viagem_id'],
                    descricao=row['descricao'],
                    valor=row['valor'],
                    despesa_id=row['id']
                )
                despesa.created_at = row['created_at']
                despesas.append(despesa)

        return despesas

    @classmethod
    def get_total_by_viagem(cls, viagem_id: int) -> float:
        """Calcula o total gasto em uma viagem.

        Args:
            viagem_id (int): ID da viagem.

        Returns:
            float: Total gasto na viagem.
        """
        with db_config as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT COALESCE(SUM(valor), 0) as total FROM despesas '
                'WHERE viagem_id=?',
                (viagem_id,)
            )
            result = cursor.fetchone()
            return float(result['total']) if result else 0.0

    @classmethod
    def get_all(cls) -> List['Despesa']:
        """Retorna todas as despesas cadastradas.

        Returns:
            List[Despesa]: Lista de todas as despesas.
        """
        despesas = []

        with db_config as conn:
            cursor = conn.cursor()
            cursor.execute(
                'SELECT id, viagem_id, descricao, valor, created_at FROM despesas '
                'ORDER BY created_at DESC'
            )

            for row in cursor.fetchall():
                despesa = cls(
                    viagem_id=row['viagem_id'],
                    descricao=row['descricao'],
                    valor=row['valor'],
                    despesa_id=row['id']
                )
                despesa.created_at = row['created_at']
                despesas.append(despesa)

        return despesas

    def to_dict(self) -> Dict[str, Any]:
        """Converte a despesa para um dicionário.

        Returns:
            Dict[str, Any]: Dados da despesa em formato de dicionário.
        """
        return {
            'id': self.id,
            'viagem_id': self.viagem_id,
            'descricao': self.descricao,
            'valor': self.valor,
            'created_at': self.created_at
        }

    def __str__(self) -> str:
        """Representação em string da despesa."""
        return (
            f"Despesa(id={self.id}, descricao='{self.descricao}', "
            f"valor={self.valor})"
        )

    def __repr__(self) -> str:
        """Representação técnica da despesa."""
        return (
            f"Despesa(viagem_id={self.viagem_id}, "
            f"descricao='{self.descricao}', "
            f"valor={self.valor}, despesa_id={self.id})"
        )
