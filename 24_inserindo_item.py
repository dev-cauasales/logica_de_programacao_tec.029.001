import os


# lista vazia
nomes = []

os.system("cls")
while True:
    print("1 - Inserir novo nome")
    print("2 - Exibir lista")
    print("3 - Sair do programa")
    opcao = input("Opção desejada: ").strip()
    os.system("cls")
    match opcao:
        case "1":
            nome = input("Informe o novo nome: ").strip().title()

            # insere novo nome na lista
            nomes.append(nome)

            os.system("cls")
            print("Nome cadastrado com sucesso!")
            continue
        case "2":
            for i,nome in enumerate(nomes, start=1):
                print(f"{i}º nome: {nome}")
            continue
        case "3":
            break
        case _:
            print("Opção inválida.")
            continue