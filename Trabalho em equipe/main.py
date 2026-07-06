"""
main.py

Programa principal: menu de linha de comando para gerenciar
usuarios e listas de compras.
"""

from shoppinglib.users import UserManager
from shoppinglib.shopping_list import ShoppingList

user_manager = UserManager()
listas = {}  # email do usuario -> ShoppingList


def menu_principal():
    print("\n===== SISTEMA DE LISTA DE COMPRAS =====")
    print("1 - Cadastrar usuario")
    print("2 - Listar usuarios")
    print("3 - Criar lista de compras para um usuario")
    print("4 - Adicionar item na lista")
    print("5 - Remover item da lista")
    print("6 - Marcar item como comprado")
    print("7 - Visualizar lista")
    print("0 - Sair")


def cadastrar_usuario():
    nome = input("Nome do usuario: ")
    email = input("Email do usuario: ")
    user_manager.cadastrar(nome, email)


def listar_usuarios():
    user_manager.listar()


def criar_lista():
    email = input("Email do usuario: ")
    usuario = user_manager.buscar_por_email(email)
    if usuario is None:
        print("Usuario nao encontrado.")
        return
    listas[email] = ShoppingList(dono=usuario)
    print(f"Lista de compras criada para {usuario.nome}.")


def obter_lista(email):
    lista = listas.get(email)
    if lista is None:
        print("Esse usuario ainda nao tem uma lista de compras.")
    return lista


def adicionar_item():
    email = input("Email do usuario: ")
    lista = obter_lista(email)
    if lista is None:
        return
    nome = input("Nome do item: ")
    quantidade = int(input("Quantidade: "))
    preco = float(input("Preco unitario: "))
    lista.adicionar_item(nome, quantidade, preco)


def remover_item():
    email = input("Email do usuario: ")
    lista = obter_lista(email)
    if lista is None:
        return
    nome = input("Nome do item a remover: ")
    lista.remover_item(nome)


def marcar_comprado():
    email = input("Email do usuario: ")
    lista = obter_lista(email)
    if lista is None:
        return
    nome = input("Nome do item comprado: ")
    lista.marcar_como_comprado(nome)


def visualizar_lista():
    email = input("Email do usuario: ")
    lista = obter_lista(email)
    if lista is None:
        return
    lista.listar_itens()


def main():
    while True:
        menu_principal()
        opcao = input("Escolha uma opcao: ")

        if opcao == "1":
            cadastrar_usuario()
        elif opcao == "2":
            listar_usuarios()
        elif opcao == "3":
            criar_lista()
        elif opcao == "4":
            adicionar_item()
        elif opcao == "5":
            remover_item()
        elif opcao == "6":
            marcar_comprado()
        elif opcao == "7":
            visualizar_lista()
        elif opcao == "0":
            print("Saindo do sistema...")
            break
        else:
            print("Opcao invalida, tente novamente.")


if __name__ == "__main__":
    main()
