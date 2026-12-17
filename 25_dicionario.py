import os 


# declaraçao de dicionario
usuario = {
    'nome':"Alex Machado",
    'idade': 41,
    'email': "alex@gmail.com",
    'cpf': "123.345.22-12"
}

os.system("cls")

# exibe dado por dado
print(f"Nome: {usuario.get('nome')}")
print(f"Idade: {usuario.get('idade')}")
print(f"E-mail: {usuario.get('email')}")
print(f"CPF: {usuario.get('cpf')}")