# TODO: exe_05.py
# crie um programa em que o usuario possa cadastrar quantos usuarios quiser, com os seguintes dados
# - Nome
# - Idade
# - E-mail
# - CPF
# - Telefone
# Ao final, o programa exibe a lista com os dados dos usuarios cadastrados.

import os
while True:
    usuarios = []

    nome = input("Digite o nome: ")
    idade= int(input("Digite a idade: "))
    email = input("Digite o e-mail: ")
    cpf = input("Digite o CPF: ")
    telefone = input("DIgite o telefone: ")

    usuario = {
        "Nome": nome,
        "Idade": idade,
        "E-mail": email,
        "CPF": cpf,
        "Telefone": telefone
    }

    usuarios.append(usuario)

    print("\nUsuário cadastrado com sucesso")

    continuar = input("\nDeseja cadastrar outro usuário? (S/N): ").strip().upper()

    if continuar != "S":
        break

    os.system("cls")

    # Exibiçâo dos usuarios cadastrados
    if len(usuarios) == 0:
        print("Nenhum usuário cadastrado.")
    else:
        for i, usuario in enumerate(usuarios, start=1):
            print(f"\n--- Usuário {i} ---")
            print(f"Nome: {usuario['Nome']}")
            print(f"Idade: {usuario['Idade']}")
            print(f"E-mail: {usuario['E-mail']}")
            print(f"CPF: {usuario['CPF']}")
            print(f"Telefone: {usuario['Telefone']}")

    print("\nTotal de usuários cadastrados:", len(usuarios))
    print("\nPrograma encerrado!")