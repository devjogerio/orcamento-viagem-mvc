"""Controller principal da aplicação de orçamento de viagem.

Este módulo contém a classe MainController que gerencia a lógica
de negócio e a comunicação entre Model e View.
"""

from typing import Dict, Any, Optional
from models.viagem import Viagem
from models.despesa import Despesa
from views.main_view import MainView
from config.database import db_config


class MainController:
    """Controller principal que gerencia a lógica da aplicação."""

    def __init__(self, view: MainView):
        """Inicializa o controller.

        Args:
            view (MainView): Instância da view principal.
        """
        self.view = view
        self.current_viagem: Optional[Viagem] = None

        # Conectar callbacks da view
        self._setup_view_callbacks()

        # Inicializar banco de dados
        self._initialize_database()

        # Carregar dados iniciais
        self.load_viagens()

    def _setup_view_callbacks(self) -> None:
        """Configura os callbacks da view."""
        self.view.on_add_viagem = self.add_viagem
        self.view.on_add_despesa = self.add_despesa
        self.view.on_viagem_selected = self.select_viagem

    def _initialize_database(self) -> None:
        """Inicializa o banco de dados."""
        try:
            db_config.initialize_database()
        except Exception as e:
            self.view.show_error(
                "Erro de Banco de Dados",
                f"Não foi possível inicializar o banco de dados: {str(e)}"
            )

    def add_viagem(self, viagem_data: Dict[str, Any]) -> None:
        """Adiciona uma nova viagem.

        Args:
            viagem_data (Dict[str, Any]): Dados da viagem a ser adicionada.
        """
        try:
            # Validar dados de entrada
            if not self._validate_viagem_data(viagem_data):
                return

            # Converter orçamento para float
            orcamento = float(viagem_data['orcamento'].replace(',', '.'))

            # Criar e salvar viagem
            viagem = Viagem(
                nome=viagem_data['nome'],
                destino=viagem_data['destino'],
                data=viagem_data['data'],
                orcamento=orcamento
            )

            viagem.save()

            # Atualizar interface
            self.view.clear_viagem_form()
            self.load_viagens()

            self.view.show_info(
                "Sucesso",
                f"Viagem '{viagem.nome}' adicionada com sucesso!"
            )

        except ValueError as e:
            self.view.show_warning("Dados Inválidos", str(e))
        except Exception as e:
            self.view.show_error(
                "Erro",
                f"Erro ao adicionar viagem: {str(e)}"
            )

    def add_despesa(self, despesa_data: Dict[str, Any]) -> None:
        """Adiciona uma nova despesa.

        Args:
            despesa_data (Dict[str, Any]): Dados da despesa a ser adicionada.
        """
        try:
            # Validar dados de entrada
            if not self._validate_despesa_data(despesa_data):
                return

            # Converter valor para float
            valor = float(despesa_data['valor'].replace(',', '.'))

            # Criar e salvar despesa
            despesa = Despesa(
                viagem_id=despesa_data['viagem_id'],
                descricao=despesa_data['descricao'],
                valor=valor
            )

            despesa.save()

            # Atualizar interface
            self.view.clear_despesa_form()
            self.load_despesas(despesa_data['viagem_id'])

            self.view.show_info(
                "Sucesso",
                f"Despesa '{despesa.descricao}' adicionada com sucesso!"
            )

        except ValueError as e:
            self.view.show_warning("Dados Inválidos", str(e))
        except Exception as e:
            self.view.show_error(
                "Erro",
                f"Erro ao adicionar despesa: {str(e)}"
            )

    def select_viagem(self, viagem_id: int) -> None:
        """Seleciona uma viagem e carrega suas despesas.

        Args:
            viagem_id (int): ID da viagem selecionada.
        """
        try:
            self.current_viagem = Viagem.get_by_id(viagem_id)
            if self.current_viagem:
                self.load_despesas(viagem_id)
            else:
                self.view.show_error(
                    "Erro",
                    "Viagem não encontrada."
                )
        except Exception as e:
            self.view.show_error(
                "Erro",
                f"Erro ao selecionar viagem: {str(e)}"
            )

    def load_viagens(self) -> None:
        """Carrega todas as viagens e atualiza a interface."""
        try:
            viagens = Viagem.get_all()
            viagens_data = [viagem.to_dict() for viagem in viagens]
            self.view.update_viagens_list(viagens_data)
        except Exception as e:
            self.view.show_error(
                "Erro",
                f"Erro ao carregar viagens: {str(e)}"
            )

    def load_despesas(self, viagem_id: int) -> None:
        """Carrega as despesas de uma viagem específica.

        Args:
            viagem_id (int): ID da viagem.
        """
        try:
            despesas = Despesa.get_by_viagem(viagem_id)
            total = Despesa.get_total_by_viagem(viagem_id)

            despesas_data = [despesa.to_dict() for despesa in despesas]
            self.view.update_despesas_list(despesas_data, total)

        except Exception as e:
            self.view.show_error(
                "Erro",
                f"Erro ao carregar despesas: {str(e)}"
            )

    def _validate_viagem_data(self, data: Dict[str, Any]) -> bool:
        """Valida os dados de uma viagem.

        Args:
            data (Dict[str, Any]): Dados da viagem.

        Returns:
            bool: True se os dados são válidos.
        """
        # Verificar campos obrigatórios
        required_fields = ['nome', 'destino', 'data', 'orcamento']
        for field in required_fields:
            if not data.get(field) or not data[field].strip():
                self.view.show_warning(
                    "Campos Obrigatórios",
                    f"O campo '{field}' é obrigatório."
                )
                return False

        # Validar orçamento
        try:
            orcamento = float(data['orcamento'].replace(',', '.'))
            if orcamento <= 0:
                self.view.show_warning(
                    "Valor Inválido",
                    "O orçamento deve ser maior que zero."
                )
                return False
        except ValueError:
            self.view.show_warning(
                "Valor Inválido",
                "O orçamento deve ser um número válido."
            )
            return False

        return True

    def _validate_despesa_data(self, data: Dict[str, Any]) -> bool:
        """Valida os dados de uma despesa.

        Args:
            data (Dict[str, Any]): Dados da despesa.

        Returns:
            bool: True se os dados são válidos.
        """
        # Verificar campos obrigatórios
        if not data.get('descricao') or not data['descricao'].strip():
            self.view.show_warning(
                "Campos Obrigatórios",
                "A descrição da despesa é obrigatória."
            )
            return False

        if not data.get('valor') or not data['valor'].strip():
            self.view.show_warning(
                "Campos Obrigatórios",
                "O valor da despesa é obrigatório."
            )
            return False

        # Validar valor
        try:
            valor = float(data['valor'].replace(',', '.'))
            if valor <= 0:
                self.view.show_warning(
                    "Valor Inválido",
                    "O valor da despesa deve ser maior que zero."
                )
                return False
        except ValueError:
            self.view.show_warning(
                "Valor Inválido",
                "O valor da despesa deve ser um número válido."
            )
            return False

        # Verificar se há viagem selecionada
        if not data.get('viagem_id'):
            self.view.show_warning(
                "Viagem Não Selecionada",
                "Selecione uma viagem antes de adicionar despesas."
            )
            return False

        return True

    def get_viagem_summary(self, viagem_id: int) -> Dict[str, Any]:
        """Retorna um resumo da viagem com estatísticas.

        Args:
            viagem_id (int): ID da viagem.

        Returns:
            Dict[str, Any]: Resumo da viagem.
        """
        try:
            viagem = Viagem.get_by_id(viagem_id)
            if not viagem:
                return {}

            total_gasto = Despesa.get_total_by_viagem(viagem_id)
            despesas_count = len(Despesa.get_by_viagem(viagem_id))
            saldo_restante = viagem.orcamento - total_gasto
            percentual_gasto = (
                (total_gasto / viagem.orcamento) * 100
                if viagem.orcamento > 0 else 0
            )

            return {
                'viagem': viagem.to_dict(),
                'total_gasto': total_gasto,
                'saldo_restante': saldo_restante,
                'percentual_gasto': percentual_gasto,
                'despesas_count': despesas_count,
                'status': (
                    'Dentro do orçamento' if saldo_restante >= 0
                    else 'Acima do orçamento'
                )
            }

        except Exception as e:
            self.view.show_error(
                "Erro",
                f"Erro ao gerar resumo da viagem: {str(e)}"
            )
            return {}

    def cleanup(self) -> None:
        """Limpa recursos utilizados pelo controller."""
        try:
            db_config.close_connection()
        except Exception as e:
            print(f"Erro ao fechar conexão com banco: {e}")
