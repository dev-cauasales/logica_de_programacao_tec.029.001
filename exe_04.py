import os


nomes = []

os.system("cls")
while True:
    print("1 - Inserir nome e exibir lista")
    print("2 - Sair")
    opcao = input("Opção desejada: ").strip()
    os.system("cls")
    match opcao:
         case "1":
          novo_nome = input("Informe o novo nome:").strip().title()
          nomes.append(novo_nome)
          os.system("cls")
          print("Novo nome cadastrado com sucesso.")
          nomes.sort()
          for nome in nomes:
           print(nome)
           continue
         case "2": 
              break
         case _:
              print("Opção invalida")
              continue

# TODO exe_04.py
#Crie um programa em que o usuario monta uma lista de nomes de pessoas, e o programa exibe a lista em ordem alfabetica
