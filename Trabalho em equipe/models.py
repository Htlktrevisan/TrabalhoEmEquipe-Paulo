"""
models.py

Define as estruturas de dados basicas usadas pelo sistema:
- Item: um produto dentro de uma lista de compras.
"""


class Item:
    def __init__(self, nome, quantidade, preco, comprado=False):
        self.nome = nome
        self.quantidade = quantidade
        self.preco = preco
        self.comprado = comprado

    def total(self):
        return self.quantidade * self.preco

    def marcar_comprado(self):
        self.comprado = True

    def __str__(self):
        status = "[X]" if self.comprado else "[ ]"
        return f"{status} {self.nome} - {self.quantidade}x R$ {self.preco:.2f} = R$ {self.total():.2f}"
