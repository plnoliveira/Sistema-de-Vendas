"""
tela_venda.py - CAMADA DE APRESENTACAO (GUI)
==============================================
Tela de registro de uma nova venda em Tkinter.
Monta os objetos de negocio (Venda, ItemVenda) apenas por meio de
sua interface publica e delega a gravacao ao VendaDAO.
"""

import tkinter as tk
from tkinter import ttk, messagebox

from modelo import ItemVenda, Venda


class TelaVenda:
    def __init__(self, master, produto_dao, venda_dao):
        self.__produto_dao = produto_dao
        self.__venda_dao = venda_dao
        self.__venda = Venda(self.__venda_dao.proximo_numero())

        self.__janela = tk.Toplevel(master)
        self.__janela.title(f"Venda N. {self.__venda.numero}")
        self.__janela.geometry("620x470")
        self.__janela.grab_set()

        self.__montar_widgets()

    # ------------------------------------------------ construcao da tela
    def __montar_widgets(self):
        frame = ttk.Frame(self.__janela, padding=15)
        frame.pack(expand=True, fill="both")

        ttk.Label(frame, text=f"VENDA N. {self.__venda.numero}",
                  font=("Segoe UI", 14, "bold")).pack()

        # ---- selecao de produto ----
        form = ttk.LabelFrame(frame, text="Adicionar Item", padding=10)
        form.pack(fill="x", pady=(10, 0))

        ttk.Label(form, text="Produto:").grid(row=0, column=0, sticky="w")
        self.__cmb_produto = ttk.Combobox(form, width=40, state="readonly")
        self.__cmb_produto.grid(row=0, column=1, padx=5, pady=3, sticky="w")
        self.__carregar_produtos()

        ttk.Label(form, text="Quantidade:").grid(row=1, column=0, sticky="w")
        self.__spn_qtd = ttk.Spinbox(form, from_=1, to=999, width=8)
        self.__spn_qtd.set(1)
        self.__spn_qtd.grid(row=1, column=1, padx=5, pady=3, sticky="w")

        botoes = ttk.Frame(form)
        botoes.grid(row=2, column=0, columnspan=2, pady=(8, 0))
        ttk.Button(botoes, text="Adicionar Item",
                   command=self.__adicionar_item).pack(side="left", padx=4)
        ttk.Button(botoes, text="Remover Item Selecionado",
                   command=self.__remover_item).pack(side="left", padx=4)

        # ---- itens da venda ----
        colunas = ("produto", "qtd", "unitario", "subtotal")
        self.__tree = ttk.Treeview(frame, columns=colunas, show="headings",
                                   height=8)
        for col, titulo, largura, anchor in (
            ("produto", "Produto", 260, "w"),
            ("qtd", "Qtd", 60, "center"),
            ("unitario", "Preco Unit. (R$)", 120, "e"),
            ("subtotal", "Subtotal (R$)", 110, "e"),
        ):
            self.__tree.heading(col, text=titulo)
            self.__tree.column(col, width=largura, anchor=anchor)
        self.__tree.pack(expand=True, fill="both", pady=(12, 0))

        # ---- total e finalizacao ----
        rodape = ttk.Frame(frame)
        rodape.pack(fill="x", pady=(10, 0))
        self.__lbl_total = ttk.Label(rodape, text="TOTAL: R$ 0.00",
                                     font=("Segoe UI", 12, "bold"))
        self.__lbl_total.pack(side="left")
        ttk.Button(rodape, text="Cancelar",
                   command=self.__cancelar).pack(side="right", padx=4)
        ttk.Button(rodape, text="Finalizar Venda",
                   command=self.__finalizar).pack(side="right", padx=4)

    # ------------------------------------------------ utilitarios
    def __carregar_produtos(self):
        self.__produtos = sorted(self.__produto_dao.get_all(),
                                 key=lambda p: p.codigo)
        self.__cmb_produto["values"] = [str(p) for p in self.__produtos]
        if self.__produtos:
            self.__cmb_produto.current(0)

    def __atualizar_itens(self):
        self.__tree.delete(*self.__tree.get_children())
        for item in self.__venda.itens:
            self.__tree.insert(
                "", "end", iid=str(item.produto.codigo),
                values=(item.produto.nome, item.quantidade,
                        f"{item.preco_unitario:.2f}",
                        f"{item.calcular_subtotal():.2f}"))
        self.__lbl_total.config(
            text=f"TOTAL: R$ {self.__venda.calcular_total():.2f}")

    # ------------------------------------------------ acoes
    def __adicionar_item(self):
        try:
            indice = self.__cmb_produto.current()
            if indice < 0:
                raise ValueError("Selecione um produto.")
            try:
                quantidade = int(self.__spn_qtd.get())
            except ValueError:
                raise ValueError("Quantidade deve ser um numero inteiro.")

            produto = self.__produtos[indice]
            if any(i.produto.codigo == produto.codigo
                   for i in self.__venda.itens):
                raise ValueError(
                    "Produto ja esta na venda. Remova-o para alterar a quantidade.")

            self.__venda.adicionar_item(ItemVenda(produto, quantidade))
            self.__atualizar_itens()
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro), parent=self.__janela)

    def __remover_item(self):
        selecao = self.__tree.selection()
        if not selecao:
            messagebox.showwarning("Aviso", "Selecione um item na lista.",
                                   parent=self.__janela)
            return
        if self.__venda.remover_item(int(selecao[0])):
            self.__atualizar_itens()
        else:
            messagebox.showerror("Erro", "Produto nao encontrado na venda.",
                                 parent=self.__janela)

    def __finalizar(self):
        try:
            self.__venda.finalizar()
            self.__venda_dao.add(self.__venda)
            messagebox.showinfo(
                "Venda Finalizada",
                f"Venda N. {self.__venda.numero} finalizada.\n"
                f"Total: R$ {self.__venda.calcular_total():.2f}",
                parent=self.__janela)
            self.__janela.destroy()
        except ValueError as erro:
            messagebox.showerror("Erro", str(erro), parent=self.__janela)

    def __cancelar(self):
        if messagebox.askyesno("Cancelar",
                               "Cancelar esta venda? Os itens serao perdidos.",
                               parent=self.__janela):
            self.__janela.destroy()
