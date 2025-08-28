"""View principal da aplicação de orçamento de viagem.

Este módulo contém a classe MainView que gerencia toda a interface
gráfica da aplicação usando Tkinter.
"""

import tkinter as tk
from tkinter import ttk, messagebox
from typing import Callable, Optional, List, Dict, Any


class MainView:
    """Classe responsável pela interface gráfica principal."""

    def __init__(self, root: tk.Tk):
        """Inicializa a view principal.

        Args:
            root (tk.Tk): Janela principal da aplicação.
        """
        self.root = root
        self.selected_viagem_id: Optional[int] = None

        # Callbacks para o controller
        self.on_add_viagem: Optional[Callable] = None
        self.on_add_despesa: Optional[Callable] = None
        self.on_viagem_selected: Optional[Callable] = None

        self._setup_window()
        self._create_widgets()

    def _setup_window(self) -> None:
        """Configura a janela principal."""
        self.root.title('Orçamento de Viagem - MVC')
        self.root.geometry('800x600')
        self.root.resizable(True, True)

        # Configurar grid weights para responsividade
        self.root.grid_rowconfigure(1, weight=1)
        self.root.grid_rowconfigure(3, weight=1)
        self.root.grid_columnconfigure(0, weight=1)

    def _create_widgets(self) -> None:
        """Cria todos os widgets da interface."""
        self._create_viagem_frame()
        self._create_viagens_list()
        self._create_despesa_frame()
        self._create_despesas_list()
        self._create_status_bar()

    def _create_viagem_frame(self) -> None:
        """Cria o frame para cadastro de viagens."""
        frame_viagem = ttk.LabelFrame(self.root, text='Nova Viagem', padding=10)
        frame_viagem.grid(row=0, column=0, sticky='ew', padx=10, pady=5)
        frame_viagem.grid_columnconfigure(1, weight=1)
        frame_viagem.grid_columnconfigure(3, weight=1)

        # Campos de entrada
        ttk.Label(frame_viagem, text='Nome:').grid(
            row=0, column=0, sticky='w', padx=(0, 5)
        )
        self.nome_entry = ttk.Entry(frame_viagem, width=20)
        self.nome_entry.grid(row=0, column=1, sticky='ew', padx=(0, 10))

        ttk.Label(frame_viagem, text='Destino:').grid(
            row=0, column=2, sticky='w', padx=(0, 5)
        )
        self.destino_entry = ttk.Entry(frame_viagem, width=20)
        self.destino_entry.grid(row=0, column=3, sticky='ew')

        ttk.Label(frame_viagem, text='Data:').grid(
            row=1, column=0, sticky='w', padx=(0, 5), pady=(5, 0)
        )
        self.data_entry = ttk.Entry(frame_viagem, width=20)
        self.data_entry.grid(
            row=1, column=1, sticky='ew', padx=(0, 10), pady=(5, 0)
        )

        ttk.Label(frame_viagem, text='Orçamento (R$):').grid(
            row=1, column=2, sticky='w', padx=(0, 5), pady=(5, 0)
        )
        self.orcamento_entry = ttk.Entry(frame_viagem, width=20)
        self.orcamento_entry.grid(row=1, column=3, sticky='ew', pady=(5, 0))

        # Botão de adicionar
        self.btn_add_viagem = ttk.Button(
            frame_viagem,
            text='Adicionar Viagem',
            command=self._handle_add_viagem
        )
        self.btn_add_viagem.grid(row=2, column=0, columnspan=4, pady=(10, 0))

    def _create_viagens_list(self) -> None:
        """Cria a lista de viagens."""
        # Frame container
        frame_list = ttk.Frame(self.root)
        frame_list.grid(row=1, column=0, sticky='nsew', padx=10, pady=5)
        frame_list.grid_rowconfigure(0, weight=1)
        frame_list.grid_columnconfigure(0, weight=1)

        # Treeview com scrollbar
        columns = ('Nome', 'Destino', 'Data', 'Orçamento')
        self.viagens_tree = ttk.Treeview(
            frame_list, columns=columns, show='headings', height=8
        )

        # Configurar colunas
        self.viagens_tree.heading('Nome', text='Nome')
        self.viagens_tree.heading('Destino', text='Destino')
        self.viagens_tree.heading('Data', text='Data')
        self.viagens_tree.heading('Orçamento', text='Orçamento')

        self.viagens_tree.column('Nome', width=150)
        self.viagens_tree.column('Destino', width=150)
        self.viagens_tree.column('Data', width=100)
        self.viagens_tree.column('Orçamento', width=120)

        # Scrollbar
        scrollbar_viagens = ttk.Scrollbar(
            frame_list, orient='vertical', command=self.viagens_tree.yview
        )
        self.viagens_tree.configure(yscrollcommand=scrollbar_viagens.set)

        # Grid
        self.viagens_tree.grid(row=0, column=0, sticky='nsew')
        scrollbar_viagens.grid(row=0, column=1, sticky='ns')

        # Bind selection event
        self.viagens_tree.bind(
            '<<TreeviewSelect>>', self._handle_viagem_select
        )

    def _create_despesa_frame(self) -> None:
        """Cria o frame para cadastro de despesas."""
        # Frame para formulário de despesa
        # (desabilitado inicialmente)
        frame_despesa = ttk.LabelFrame(
            self.root, text='Despesas da Viagem Selecionada', padding=10
        )
        frame_despesa.grid(row=2, column=0, sticky='ew', padx=10, pady=5)
        frame_despesa.grid_columnconfigure(1, weight=1)
        frame_despesa.grid_columnconfigure(3, weight=1)

        # Campos de entrada
        ttk.Label(frame_despesa, text='Descrição:').grid(
            row=0, column=0, sticky='w', padx=(0, 5)
        )
        self.desc_entry = ttk.Entry(frame_despesa, width=30)
        self.desc_entry.grid(row=0, column=1, sticky='ew', padx=(0, 10))

        ttk.Label(frame_despesa, text='Valor (R$):').grid(
            row=0, column=2, sticky='w', padx=(0, 5)
        )
        self.valor_entry = ttk.Entry(frame_despesa, width=15)
        self.valor_entry.grid(row=0, column=3, sticky='ew', padx=(0, 10))

        # Botão de adicionar
        self.btn_add_despesa = ttk.Button(
            frame_despesa,
            text='Adicionar Despesa',
            command=self._handle_add_despesa,
            state='disabled'
        )
        self.btn_add_despesa.grid(row=0, column=4, padx=(5, 0))

    def _create_despesas_list(self) -> None:
        """Cria a lista de despesas."""
        # Frame container
        frame_list = ttk.Frame(self.root)
        frame_list.grid(row=3, column=0, sticky='nsew', padx=10, pady=5)
        frame_list.grid_rowconfigure(0, weight=1)
        frame_list.grid_columnconfigure(0, weight=1)

        # Treeview com scrollbar
        self.despesas_tree = ttk.Treeview(
            frame_list,
            columns=('Descrição', 'Valor'),
            show='headings',
            height=8
        )

        # Configurar colunas
        self.despesas_tree.heading('Descrição', text='Descrição')
        self.despesas_tree.heading('Valor', text='Valor')

        self.despesas_tree.column('Descrição', width=400)
        self.despesas_tree.column('Valor', width=120)

        # Scrollbar
        scrollbar_v2 = ttk.Scrollbar(
            frame_list, orient='vertical', command=self.despesas_tree.yview
        )
        self.despesas_tree.configure(yscrollcommand=scrollbar_v2.set)

        # Grid
        self.despesas_tree.grid(row=0, column=0, sticky='nsew')
        scrollbar_v2.grid(row=0, column=1, sticky='ns')

    def _create_status_bar(self) -> None:
        """Cria a barra de status."""
        status_frame = ttk.Frame(self.root)
        status_frame.grid(row=4, column=0, sticky='ew', padx=10, pady=5)
        status_frame.grid_columnconfigure(0, weight=1)

        self.total_label = ttk.Label(
            status_frame,
            text='Total Gasto: R$ 0,00',
            font=('TkDefaultFont', 10, 'bold')
        )
        self.total_label.grid(row=0, column=0, sticky='w')

        self.status_label = ttk.Label(
            status_frame,
            text='Selecione uma viagem para ver as despesas',
            foreground='gray'
        )
        self.status_label.grid(row=0, column=1, sticky='e')

    def _handle_add_viagem(self) -> None:
        """Manipula o evento de adicionar viagem."""
        if self.on_add_viagem:
            viagem_data = {
                'nome': self.nome_entry.get().strip(),
                'destino': self.destino_entry.get().strip(),
                'data': self.data_entry.get().strip(),
                'orcamento': self.orcamento_entry.get().strip()
            }
            self.on_add_viagem(viagem_data)

    def _handle_add_despesa(self) -> None:
        """Manipula o evento de adicionar despesa."""
        if self.on_add_despesa and self.selected_viagem_id:
            despesa_data = {
                'viagem_id': self.selected_viagem_id,
                'descricao': self.desc_entry.get().strip(),
                'valor': self.valor_entry.get().strip()
            }
            self.on_add_despesa(despesa_data)

    def _handle_viagem_select(self, event) -> None:
        """Manipula a seleção de uma viagem."""
        selected = self.viagens_tree.selection()
        if selected and self.on_viagem_selected:
            self.selected_viagem_id = int(selected[0])
            self.btn_add_despesa.config(state='normal')
            self.on_viagem_selected(self.selected_viagem_id)
        else:
            self.selected_viagem_id = None
            self.btn_add_despesa.config(state='disabled')

    def clear_viagem_form(self) -> None:
        """Limpa o formulário de viagem."""
        self.nome_entry.delete(0, tk.END)
        self.destino_entry.delete(0, tk.END)
        self.data_entry.delete(0, tk.END)
        self.orcamento_entry.delete(0, tk.END)

    def clear_despesa_form(self) -> None:
        """Limpa o formulário de despesa."""
        self.desc_entry.delete(0, tk.END)
        self.valor_entry.delete(0, tk.END)

    def update_viagens_list(self, viagens: List[Dict[str, Any]]) -> None:
        """Atualiza a lista de viagens.

        Args:
            viagens (List[Dict[str, Any]]): Lista de viagens para exibir.
        """
        # Limpar lista atual
        for item in self.viagens_tree.get_children():
            self.viagens_tree.delete(item)

        # Adicionar viagens
        for viagem in viagens:
            self.viagens_tree.insert(
                '',
                tk.END,
                iid=viagem['id'],
                values=(
                    viagem['nome'],
                    viagem['destino'],
                    viagem['data'],
                    f"R$ {viagem['orcamento']:.2f}"
                )
            )

    def update_despesas_list(
        self, despesas: List[Dict[str, Any]], total: float
    ) -> None:
        """Atualiza a lista de despesas.

        Args:
            despesas (List[Dict[str, Any]]): Lista de despesas para exibir.
            total (float): Total gasto na viagem.
        """
        # Limpar lista atual
        for item in self.despesas_tree.get_children():
            self.despesas_tree.delete(item)

        # Adicionar despesas
        for despesa in despesas:
            self.despesas_tree.insert(
                '',
                tk.END,
                values=(
                    despesa['descricao'],
                    f"R$ {despesa['valor']:.2f}"
                )
            )

        # Atualizar total
        self.total_label.config(text=f'Total Gasto: R$ {total:.2f}')

        # Atualizar status
        if despesas:
            self.status_label.config(text=f'{len(despesas)} despesa(s) cadastrada(s)')
        else:
            self.status_label.config(text='Nenhuma despesa cadastrada para esta viagem')

    def show_error(self, title: str, message: str) -> None:
        """Exibe uma mensagem de erro.

        Args:
            title (str): Título da mensagem.
            message (str): Conteúdo da mensagem.
        """
        messagebox.showerror(title, message)

    def show_warning(self, title: str, message: str) -> None:
        """Exibe uma mensagem de aviso.

        Args:
            title (str): Título da mensagem.
            message (str): Conteúdo da mensagem.
        """
        messagebox.showwarning(title, message)

    def show_info(self, title: str, message: str) -> None:
        """Exibe uma mensagem informativa.

        Args:
            title (str): Título da mensagem.
            message (str): Conteúdo da mensagem.
        """
        messagebox.showinfo(title, message)
