import pickle
import os
from abc import ABC, abstractmethod


class DAO(ABC):
    @abstractmethod
    def __init__(self, datasource: str = ''):
        self.__datasource = datasource
        self.__cache = {}
        try:
            self.__load()
        except (FileNotFoundError, EOFError):
            self.__dump()

    def __dump(self):
        with open(self.__datasource, 'wb') as arquivo:
            pickle.dump(self.__cache, arquivo)

    def __load(self):
        with open(self.__datasource, 'rb') as arquivo:
            self.__cache = pickle.load(arquivo)

    # ---- operacoes CRUD genericas ----
    def add(self, key, obj):
        self.__cache[key] = obj
        self.__dump()

    def update(self, key, obj):
        if key in self.__cache:
            self.__cache[key] = obj
            self.__dump()
        else:
            raise KeyError(f"Chave {key} nao encontrada.")

    def get(self, key):
        return self.__cache.get(key)

    def remove(self, key):
        if key in self.__cache:
            self.__cache.pop(key)
            self.__dump()
        else:
            raise KeyError(f"Chave {key} nao encontrada.")

    def get_all(self) -> list:
        return list(self.__cache.values())

    def get_keys(self) -> list:
        return list(self.__cache.keys())


class ProdutoDAO(DAO):
    def __init__(self, datasource: str = 'produtos.pkl'):
        super().__init__(datasource)

    def add(self, produto):
        super().add(produto.codigo, produto)

    def update(self, produto):
        super().update(produto.codigo, produto)


class VendaDAO(DAO):
    def __init__(self, datasource: str = 'vendas.pkl'):
        super().__init__(datasource)

    def add(self, venda):
        super().add(venda.numero, venda)

    def update(self, venda):
        super().update(venda.numero, venda)

    def proximo_numero(self) -> int:
        chaves = self.get_keys()
        return (max(chaves) + 1) if chaves else 1
