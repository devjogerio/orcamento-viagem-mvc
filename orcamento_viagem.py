import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# Banco de dados
conn = sqlite3.connect('orcamento_viagem.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS viagens (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    destino TEXT NOT NULL,
    data TEXT NOT NULL,
    orcamento REAL NOT NULL
)''')
c.execute('''CREATE TABLE IF NOT EXISTS despesas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    viagem_id INTEGER,
    descricao TEXT NOT NULL,
    valor REAL NOT NULL,
    FOREIGN KEY(viagem_id) REFERENCES viagens(id)
)''')
conn.commit()


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Orçamento de Viagem')
        self.geometry('600x400')
        self.create_widgets()
        self.selected_viagem_id = None
        self.load_viagens()

    def create_widgets(self):
        # Frame de cadastro de viagem
        frame_viagem = ttk.LabelFrame(self, text='Nova Viagem')
        frame_viagem.pack(fill='x', padx=10, pady=5)
        ttk.Label(frame_viagem, text='Nome:').grid(row=0, column=0)
        self.nome_entry = ttk.Entry(frame_viagem)
        self.nome_entry.grid(row=0, column=1)
        ttk.Label(frame_viagem, text='Destino:').grid(row=0, column=2)
        self.destino_entry = ttk.Entry(frame_viagem)
        self.destino_entry.grid(row=0, column=3)
        ttk.Label(frame_viagem, text='Data:').grid(row=1, column=0)
        self.data_entry = ttk.Entry(frame_viagem)
        self.data_entry.grid(row=1, column=1)
        ttk.Label(frame_viagem, text='Orçamento:').grid(row=1, column=2)
        self.orcamento_entry = ttk.Entry(frame_viagem)
        self.orcamento_entry.grid(row=1, column=3)
        ttk.Button(frame_viagem, text='Adicionar Viagem', command=self.add_viagem).grid(
            row=2, column=0, columnspan=4, pady=5)

        # Lista de viagens
        self.viagens_tree = ttk.Treeview(self, columns=(
            'Destino', 'Data', 'Orçamento'), show='headings')
        self.viagens_tree.heading('Destino', text='Destino')
        self.viagens_tree.heading('Data', text='Data')
        self.viagens_tree.heading('Orçamento', text='Orçamento')
        self.viagens_tree.pack(fill='x', padx=10, pady=5)
        self.viagens_tree.bind('<<TreeviewSelect>>', self.on_viagem_select)

        # Frame de despesas
        frame_despesa = ttk.LabelFrame(
            self, text='Despesas da Viagem Selecionada')
        frame_despesa.pack(fill='x', padx=10, pady=5)
        ttk.Label(frame_despesa, text='Descrição:').grid(row=0, column=0)
        self.desc_entry = ttk.Entry(frame_despesa)
        self.desc_entry.grid(row=0, column=1)
        ttk.Label(frame_despesa, text='Valor:').grid(row=0, column=2)
        self.valor_entry = ttk.Entry(frame_despesa)
        self.valor_entry.grid(row=0, column=3)
        ttk.Button(frame_despesa, text='Adicionar Despesa',
                   command=self.add_despesa).grid(row=0, column=4, padx=5)

        # Lista de despesas
        self.despesas_tree = ttk.Treeview(
            self, columns=('Descrição', 'Valor'), show='headings')
        self.despesas_tree.heading('Descrição', text='Descrição')
        self.despesas_tree.heading('Valor', text='Valor')
        self.despesas_tree.pack(fill='x', padx=10, pady=5)

        # Total
        self.total_label = ttk.Label(self, text='Total Gasto: R$ 0.00')
        self.total_label.pack(pady=5)

    def add_viagem(self):
        nome = self.nome_entry.get()
        destino = self.destino_entry.get()
        data = self.data_entry.get()
        orcamento = self.orcamento_entry.get()
        if not nome or not destino or not data or not orcamento:
            messagebox.showwarning(
                'Atenção', 'Preencha todos os campos da viagem.')
            return
        try:
            orcamento = float(orcamento)
        except ValueError:
            messagebox.showwarning('Atenção', 'Orçamento deve ser um número.')
            return
        c.execute('INSERT INTO viagens (nome, destino, data, orcamento) VALUES (?, ?, ?, ?)',
                  (nome, destino, data, orcamento))
        conn.commit()
        self.load_viagens()
        self.nome_entry.delete(0, tk.END)
        self.destino_entry.delete(0, tk.END)
        self.data_entry.delete(0, tk.END)
        self.orcamento_entry.delete(0, tk.END)

    def load_viagens(self):
        for i in self.viagens_tree.get_children():
            self.viagens_tree.delete(i)
        c.execute('SELECT id, nome, destino, data, orcamento FROM viagens')
        for row in c.fetchall():
            self.viagens_tree.insert('', tk.END, iid=row[0], values=(
                row[2], row[3], f'R$ {row[4]:.2f}'))

    def on_viagem_select(self, event):
        selected = self.viagens_tree.selection()
        if selected:
            self.selected_viagem_id = int(selected[0])
            self.load_despesas()

    def add_despesa(self):
        if not self.selected_viagem_id:
            messagebox.showwarning('Atenção', 'Selecione uma viagem primeiro.')
            return
        desc = self.desc_entry.get()
        valor = self.valor_entry.get()
        if not desc or not valor:
            messagebox.showwarning(
                'Atenção', 'Preencha todos os campos da despesa.')
            return
        try:
            valor = float(valor)
        except ValueError:
            messagebox.showwarning('Atenção', 'Valor deve ser um número.')
            return
        c.execute('INSERT INTO despesas (viagem_id, descricao, valor) VALUES (?, ?, ?)',
                  (self.selected_viagem_id, desc, valor))
        conn.commit()
        self.load_despesas()
        self.desc_entry.delete(0, tk.END)
        self.valor_entry.delete(0, tk.END)

    def load_despesas(self):
        for i in self.despesas_tree.get_children():
            self.despesas_tree.delete(i)
        c.execute('SELECT descricao, valor FROM despesas WHERE viagem_id=?',
                  (self.selected_viagem_id,))
        total = 0
        for row in c.fetchall():
            self.despesas_tree.insert(
                '', tk.END, values=(row[0], f'R$ {row[1]:.2f}'))
            total += row[1]
        self.total_label.config(text=f'Total Gasto: R$ {total:.2f}')


if __name__ == '__main__':
    app = App()
    app.mainloop()
    conn.close()
