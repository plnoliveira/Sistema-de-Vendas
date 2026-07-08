"""
tela_produtos.py - CAMADA DE APRESENTACAO (GUI)
=================================================
Tela de cadastro/gerenciamento de produtos (CRUD) em Tkinter.
Usa as classes de negocio somente por meio de sua interface publica
e delega toda gravacao/leitura ao ProdutoDAO.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from modelo import Produto


class TelaProdutos:
    def __init__(self, master, produto_dao):
        self.__dao = produto_dao

        self.__janela = tk.Toplevel(master)
        self.__janela.title("Gerenciar Produtos")
        self.__janela.geometry("560x430")
        self.__janela.grab_set()  # janela modal

        self.__montar_widgets()
        self.__atualizar_lista()

    # ------------------------------------------------ construcao da tela
    def __montar_widgets(self):
        frame = ttk.Frame(self.__janela, padding=15)
        frame.pack(expand=True, fill="both")

        # ---- formulario ----
        form = ttk.LabelFrame(frame, text="Dados do Produto", padding=10)
        form.pack(fill="x")

        ttk.Label(form, text="Codigo:").grid(row=0, column=0, sticky="w")
        self.__ent_codigo = ttk.Entry(form, width=10)
        self.__ent_codigo.grid(row=0, column=1, sticky="w", padx=5, pady=3)

        ttk.Label(form, text="Nome:").grid(row=1, column=0, sticky="w")
        self.__ent_nome = ttk.Entry(form, width=35)
        self.__ent_nome.grid(row=1, column=1, sticky="w", padx=5, pady=3)

        ttk.Label(form, text="Preco (R$):").grid(row=2, column=0, sticky="w")
        self.__ent_preco = ttk.Entry(form, width=12)
        self.__ent_preco.grid(row=2, column=1, sticky="w", padx=5, pady=3)

        botoes = ttk.Frame(form)
        botoes.grid(row=3, column=0, columnspan=2, pady=(8, 0))
        ttk.Button(botoes, text="Adicionar", command=self.__adicionar).pack(
            side="left", padx=4)
        ttk.Button(botoes, text="Alterar Preco", command=self.__alterar_preco).pack(
            side="left", padx=4)
        ttk.Button(botoes, text="Excluir", command=self.__excluir).pack(
            side="left", padx=4)

        # ---- lista de produtos ----
        colunas = ("codigo", "nome", "preco")
        self.__tree = ttk.Treeview(frame, columns=colunas, show="headings",
                                   height=10)
        self.__tree.heading("codigo", text="Codigo")
        self.__tree.heading("nome", text="Nome")
        self.__tree.heading("preco", text="Preco (R$)")
        self.__tree.column("codigo", width=70, anchor="center")
        self.__tree.column("nome", width=300)
        self.__tree.column("preco", width=100, anchor="e")
        self.__tree.pack(expand=True, fill="both", pady=(12, 0))
        self.__tree.bind("<<TreeviewSelect>>", self.__ao_selecionar)

    # ------------------------------------------------ utilitarios
    def __atualizar_lista(self):
        self.__tree.delete(*self.__tree.get_children())
        for p in sorted(self.__dao.get_all(), key=lambda x: x.codigo):
            self.__tree.insert("", "end", iid=str(p.codigo),
                               values=(p.codigo, p.nome, f"{p.preco:.2f}"))

    def __ler_codigo(self):
        try:
            return int(self.__ent_codigo.get())
        except ValueError:
            raise ValueError("Codigo deve ser um numero inteiro.")

    def __ler_preco(self):
        try:
            return float(self.__ent_preco.get().replace(",", "."))
        except ValueError:
            raise ValueError("Preco deve ser um numero. Ex: 28.90")

    def __ao_selecionar(self, _evento):
        selecao = self.__tree.selection()
        if not selecao:
            return
        produto = self.__dao.get(int(selecao[0]))
        if produto:
            self.__ent_codigo.delete(0, "end")
            self.__ent_codigo.insert(0, str(produto.codigo))
            self.__ent_nome.delete(0, "end")
            self.__ent_nome.insert(0, produto.nome)
            self.__ent_preco.delete(0, "end")
            self.__ent_preco.insert(0, f"{produto.preco:.2f}")

    # ------------------------------------------------ acoes
    def __adicionar(self):
        try:
            codigo = self.__ler_codigo()
            nome = self.__ent_nome.get().strip()
            preco = self.__ler_preco()

            if not nome:
                raise ValueError("Informe o nome do produto.")
            if self.__dao.get(codigo) is not None:
                raise ValueError(f"Ja existe produto com o codigo {codigo}.")

            self.__dao.add(Produto(codigo, nome, preco))
            self.__atualizar_lista()
            messagebox.showinfo("Sucesso", "Produto adicionado com sucesso.",
                                parent=self.__janela)
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro), parent=self.__janela)

    def __alterar_preco(self):
        try:
            codigo = self.__ler_codigo()
            produto = self.__dao.get(codigo)
            if produto is None:
                raise ValueError("Produto nao encontrado.")

            produto.alterar_preco(self.__ler_preco())
            self.__dao.update(produto)
            self.__atualizar_lista()
            messagebox.showinfo("Sucesso", "Preco alterado com sucesso.",
                                parent=self.__janela)
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro), parent=self.__janela)

    def __excluir(self):
        try:
            codigo = self.__ler_codigo()
            if self.__dao.get(codigo) is None:
                raise ValueError("Produto nao encontrado.")
            if messagebox.askyesno("Confirmar",
                                   f"Excluir o produto de codigo {codigo}?",
                                   parent=self.__janela):
                self.__dao.remove(codigo)
                self.__atualizar_lista()
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro), parent=self.__janela)
