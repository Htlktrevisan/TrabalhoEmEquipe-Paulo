"""
users.py

Cadastro simples de usuarios do sistema.
"""


class User:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def __str__(self):
        return f"{self.nome} <{self.email}>"


class UserManager:
    def __init__(self):
        self.usuarios = []

    def cadastrar(self, nome, email):
        for u in self.usuarios:
            if u.email == email:
                print("Ja existe um usuario com esse email.")
                return None
        novo_usuario = User(nome, email)
        self.usuarios.append(novo_usuario)
        print(f"Usuario {nome} cadastrado com sucesso!")
        return novo_usuario

    def buscar_por_email(self, email):
        for u in self.usuarios:
            if u.email == email:
                return u
        return None

    def listar(self):
        if not self.usuarios:
            print("Nenhum usuario cadastrado.")
            return
        for u in self.usuarios:
            print(u)
