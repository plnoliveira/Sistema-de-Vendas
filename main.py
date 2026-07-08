from modelo import Produto
from persistencia import ProdutoDAO, VendaDAO
from tela_principal import TelaPrincipal


def carga_inicial(produto_dao: ProdutoDAO):
    """Cadastra os produtos do sistema original na primeira execucao."""
    if produto_dao.get_all():
        return  # ja existem produtos persistidos
    produto_dao.add(Produto(1, "Arroz 5kg", 28.90))
    produto_dao.add(Produto(2, "Feijao 1kg", 8.50))
    produto_dao.add(Produto(3, "Oleo de Soja", 6.99))
    produto_dao.add(Produto(4, "Macarrao", 4.75))


def main():
    produto_dao = ProdutoDAO()   # grava em produtos.pkl
    venda_dao = VendaDAO()       # grava em vendas.pkl

    carga_inicial(produto_dao)

    app = TelaPrincipal(produto_dao, venda_dao)
    app.iniciar()


if __name__ == "__main__":
    main()
