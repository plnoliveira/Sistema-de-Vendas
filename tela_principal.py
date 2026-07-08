import tkinter as tk
from tkinter import ttk, messagebox

from tela_produtos import TelaProdutos
from tela_venda import TelaVenda
from tela_historico import TelaHistorico


class TelaPrincipal:
    def __init__(self, produto_dao, venda_dao):
        self.__produto_dao = produto_dao
        self.__venda_dao = venda_dao

        self.__root = tk.Tk()
        self.__root.title("Sistema de Vendas")
        self.__root.geometry("380x360")
        self.__root.resizable(False, False)

        self.__montar_widgets()

    def __montar_widgets(self):
        frame = ttk.Frame(self.__root, padding=25)
        frame.pack(expand=True, fill="both")

        ttk.Label(
            frame, text="SISTEMA DE VENDAS",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=(0, 5))

        ttk.Label(
            frame, text="Selecione uma opcao:",
            font=("Segoe UI", 10)
        ).pack(pady=(0, 15))

        opcoes = [
            ("Gerenciar Produtos", self.__abrir_produtos),
            ("Nova Venda", self.__abrir_venda),
            ("Historico de Vendas", self.__abrir_historico),
            ("Sair", self.__sair),
        ]
        for texto, comando in opcoes:
            ttk.Button(frame, text=texto, command=comando).pack(
                fill="x", pady=6, ipady=6
            )

    # ---- acoes dos botoes ----
    def __abrir_produtos(self):
        TelaProdutos(self.__root, self.__produto_dao)

    def __abrir_venda(self):
        if not self.__produto_dao.get_all():
            messagebox.showwarning(
                "Aviso", "Cadastre produtos antes de iniciar uma venda."
            )
            return
        TelaVenda(self.__root, self.__produto_dao, self.__venda_dao)

    def __abrir_historico(self):
        TelaHistorico(self.__root, self.__venda_dao)

    def __sair(self):
        if messagebox.askyesno("Sair", "Deseja encerrar o sistema?"):
            self.__root.destroy()

    def iniciar(self):
        self.__root.mainloop()
