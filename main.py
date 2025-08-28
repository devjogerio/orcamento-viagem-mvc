#!/usr/bin/env python3
"""Ponto de entrada principal da aplicação de orçamento de viagem.

Este módulo inicializa a aplicação seguindo o padrão MVC,
configuração do banco de dados e interface gráfica.
"""

import sys
import tkinter as tk
from tkinter import messagebox
from views.main_view import MainView
from controllers.main_controller import MainController


def main():
    """Função principal da aplicação."""
    try:
        # Criar janela principal
        root = tk.Tk()

        # Configurar comportamento de fechamento
        def on_closing():
            """Callback para fechamento da aplicação."""
            if messagebox.askokcancel("Sair", "Deseja realmente sair da aplicação?"):
                # Limpar recursos do controller
                if hasattr(main, 'controller'):
                    main.controller.cleanup()
                root.destroy()

        root.protocol("WM_DELETE_WINDOW", on_closing)

        # Criar view
        view = MainView(root)

        # Criar controller
        main.controller = MainController(view)

        # Iniciar loop principal
        root.mainloop()

    except ImportError as e:
        error_msg = (
            "Erro de importação: Módulo não encontrado.\n\n"
            f"Detalhes: {str(e)}\n\n"
            "Verifique se todos os módulos estão instalados corretamente."
        )

        # Tentar mostrar erro em GUI, senão no terminal
        try:
            root = tk.Tk()
            root.withdraw()  # Esconder janela principal
            messagebox.showerror("Erro de Importação", error_msg)
            root.destroy()
        except Exception:
            print(f"ERRO: {error_msg}")

        sys.exit(1)

    except Exception as e:
        error_msg = (
            "Erro inesperado na aplicação.\n\n"
            f"Detalhes: {str(e)}\n\n"
            "A aplicação será encerrada."
        )

        # Tentar mostrar erro em GUI, senão no terminal
        try:
            root = tk.Tk()
            root.withdraw()  # Esconder janela principal
            messagebox.showerror("Erro da Aplicação", error_msg)
            root.destroy()
        except Exception:
            print(f"ERRO: {error_msg}")

        sys.exit(1)


if __name__ == "__main__":
    main()
