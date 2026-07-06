"""
shopping_list.py

Gerencia a lista de compras: adicionar, remover, marcar itens
como comprados e calcular totais.
"""

from shoppinglib.models import Item


class ShoppingList:
    def __init__(self, dono=None):
        self.dono = dono
        self.itens = []

    def adicionar_item(self, nome, quantidade, preco):
        if quantidade <= 0:
            print("Quantidade deve ser maior que zero.")
            return
        if preco < 0:
            print("Preco nao pode ser negativo.")
            return
        item = Item(nome, quantidade, preco)
        self.itens.append(item)
        print(f"Item '{nome}' adicionado a lista.")

    def remover_item(self, nome):
        for item in self.itens:
            if item.nome.lower() == nome.lower():
                self.itens.remove(item)
                print(f"Item '{nome}' removido da lista.")
                return
        print(f"Item '{nome}' nao encontrado na lista.")

    def marcar_como_comprado(self, nome):
        for item in self.itens:
            if item.nome.lower() == nome.lower():
                item.marcar_comprado()
                print(f"Item '{nome}' marcado como comprado.")
                return
        print(f"Item '{nome}' nao encontrado na lista.")

    def total_geral(self):
        return sum(item.total() for item in self.itens)

    def total_comprado(self):
        return sum(item.total() for item in self.itens if item.comprado)

    def total_pendente(self):
        return sum(item.total() for item in self.itens if not item.comprado)

    def listar_itens(self):
        if not self.itens:
            print("A lista esta vazia.")
            return
        for item in self.itens:
            print(item)
        print(f"\nTotal geral: R$ {self.total_geral():.2f}")
        print(f"Total ja comprado: R$ {self.total_comprado():.2f}")
        print(f"Total pendente: R$ {self.total_pendente():.2f}")
