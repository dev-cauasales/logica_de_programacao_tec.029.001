import os


usuario = {}

os.system("cls")
usuario['nome'] = input("Informe o nome: ").strip().title()
usuario['idade'] = int(input("Informe a idade:"))
usuario['email'] = input("Informe o e-mail: ").strip().lower()
usuario['cpf'] = input("Informe o CPF: ").strip()
usuario['telefone'] = input("Informe o telefone: ").strip()

# exibe dados via loop
for chave, valor in usuario.items():
    print(f"{chave.capitalize()}: {valor}")
    