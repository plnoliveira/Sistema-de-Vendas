class Produto:
    def __init__(self, codigo: int, nome: str, preco: float):
        self.__codigo = codigo
        self.__nome = nome
        self.__preco = preco

    @property
    def codigo(self) -> int:
        return self.__codigo

    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self, novo_nome: str):
        if novo_nome and novo_nome.strip():
            self.__nome = novo_nome.strip()
        else:
            raise ValueError("Nome invalido.")

    @property
    def preco(self) -> float:
        return self.__preco

    def alterar_preco(self, novo_preco: float):
        if novo_preco > 0:
            self.__preco = novo_preco
        else:
            raise ValueError("Preco invalido. Deve ser maior que zero.")

    def __str__(self):
        return f"{self.__codigo} - {self.__nome} (R$ {self.__preco:.2f})"


class ItemVenda:
    def __init__(self, produto: Produto, quantidade: int):
        if quantidade <= 0:
            raise ValueError("Quantidade invalida. Deve ser maior que zero.")
        self.__produto = produto
        # guarda o preco praticado no momento da venda
        self.__preco_unitario = produto.preco
        self.__quantidade = quantidade

    @property
    def produto(self) -> Produto:
        return self.__produto

    @property
    def quantidade(self) -> int:
        return self.__quantidade

    @property
    def preco_unitario(self) -> float:
        return self.__preco_unitario

    def calcular_subtotal(self) -> float:
        return self.__preco_unitario * self.__quantidade


class Venda:
    def __init__(self, numero: int):
        self.__numero = numero
        self.__itens = []
        self.__finalizada = False

    @property
    def numero(self) -> int:
        return self.__numero

    @property
    def itens(self) -> list:
        return list(self.__itens)  # copia defensiva

    @property
    def finalizada(self) -> bool:
        return self.__finalizada

    def adicionar_item(self, item_venda: ItemVenda):
        if self.__finalizada:
            raise ValueError("Venda ja finalizada. Nao e possivel adicionar itens.")
        self.__itens.append(item_venda)

    def remover_item(self, codigo_produto: int) -> bool:
        """Retorna True se removeu, False se o produto nao esta na venda."""
        if self.__finalizada:
            raise ValueError("Venda ja finalizada. Nao e possivel remover itens.")
        for item in self.__itens:
            if item.produto.codigo == codigo_produto:
                self.__itens.remove(item)
                return True
        return False

    def calcular_total(self) -> float:
        return sum(item.calcular_subtotal() for item in self.__itens)

    def finalizar(self):
        if not self.__itens:
            raise ValueError("Nao e possivel finalizar uma venda sem itens.")
        self.__finalizada = True
