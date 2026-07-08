"""
tela_historico.py - CAMADA DE APRESENTACAO (GUI)
==================================================
Tela de consulta das vendas ja persistidas (historico), em Tkinter.
Somente leitura: recupera as vendas via VendaDAO e exibe os detalhes.
"""

import tkinter as tk
from tkinter import ttk, messagebox


class TelaHistorico:
    def __init__(self, master, venda_dao):
        self.__dao = venda_dao

        self.__janela = tk.Toplevel(master)
        self.__janela.title("Historico de Vendas")
        self.__janela.geometry("620x430")
        self.__janela.grab_set()

        self.__montar_widgets()
        self.__carregar_vendas()

    def __montar_widgets(self):
        frame = ttk.Frame(self.__janela, padding=15)
        frame.pack(expand=True, fill="both")

        ttk.Label(frame, text="HISTORICO DE VENDAS",
                  font=("Segoe UI", 14, "bold")).pack()

        conteudo = ttk.Frame(frame)
        conteudo.pack(expand=True, fill="both", pady=(12, 0))

        # ---- lista de vendas (esquerda) ----
        esquerda = ttk.LabelFrame(conteudo, text="Vendas", padding=8)
        esquerda.pack(side="left", fill="y")

        self.__lst_vendas = tk.Listbox(esquerda, width=24, height=15)
        self.__lst_vendas.pack(expand=True, fill="both")
        self.__lst_vendas.bind("<<ListboxSelect>>", self.__exibir_detalhes)

        # ---- detalhes da venda (direita) ----
        direita = ttk.LabelFrame(conteudo, text="Detalhes", padding=8)
        direita.pack(side="left", expand=True, fill="both", padx=(10, 0))

        self.__txt_detalhes = tk.Text(direita, width=48, height=15,
                                      state="disabled", font=("Consolas", 10))
        self.__txt_detalhes.pack(expand=True, fill="both")

        ttk.Button(frame, text="Fechar",
                   command=self.__janela.destroy).pack(pady=(10, 0))

    def __carregar_vendas(self):
        self.__vendas = sorted(self.__dao.get_all(), key=lambda v: v.numero)
        self.__lst_vendas.delete(0, "end")
        if not self.__vendas:
            messagebox.showinfo("Historico", "Nenhuma venda registrada ainda.",
                                parent=self.__janela)
            return
        for venda in self.__vendas:
            self.__lst_vendas.insert(
                "end",
                f"Venda {venda.numero} - R$ {venda.calcular_total():.2f}")

    def __exibir_detalhes(self, _evento):
        selecao = self.__lst_vendas.curselection()
        if not selecao:
            return
        venda = self.__vendas[selecao[0]]

        linhas = ["=" * 44, f"VENDA N. {venda.numero}", "=" * 44]
        for item in venda.itens:
            linhas.append(f"Produto:  {item.produto.nome}")
            linhas.append(f"Qtd: {item.quantidade}   "
                          f"Unit.: R$ {item.preco_unitario:.2f}   "
                          f"Subtotal: R$ {item.calcular_subtotal():.2f}")
            linhas.append("-" * 44)
        linhas.append(f"TOTAL DA VENDA: R$ {venda.calcular_total():.2f}")
        linhas.append("=" * 44)

        self.__txt_detalhes.config(state="normal")
        self.__txt_detalhes.delete("1.0", "end")
        self.__txt_detalhes.insert("1.0", "\n".join(linhas))
        self.__txt_detalhes.config(state="disabled")
