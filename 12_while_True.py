# laço de repetição
while True:
    #menu
    print("1 - Calcular media do aluno")
    print("2 - Sair do programa")
    opçao = input(" Opção desejada: ").strip()

    match opçao:
        case "1":
            aluno = input("Informe o nome do aluno: ").strip().title()
            nota1 = int(input("Informe a primeira nota: "))
            nota2 = int(input("Informe a segunda nota: "))
            media = (nota1 + nota2) / 2

            print(f"A média do aluno é: {media:.2f}")

            if media >= 7:
                print(f"O aluno {aluno} está aprovado")
            else:
                print(f"O aluno {aluno} está reprovado")
            continue
        case "2":
            print("Programa encerrado")
            break
        case _:
            print("Opção inválida.")
            continue