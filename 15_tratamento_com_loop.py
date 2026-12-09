while True:
    print("1 - calcular IMC")
    print("2 - Sair do programa")
    try:
        opçao = input("Informe a opção desejada: ").strip()

        match opçao:
            case "1":
                nome = input("Informe seu nome: ").strip().title()
                altura = float(input("Informe sua altura: "))
                peso = float(input("Informe seu peso: "))

                imc = peso / (altura ** 2)

                print(f"Nome: {nome}")
                print(f"Altura: {altura:.2f}")
                print(f"Peso: {peso:.2f}")
                print(f"IMC: {imc:.2f}")

                print(f"Valor do IMC de {nome} é: {imc:.2f}")
                continue 
            case "2":
                break
            case _:
                print("Opção inválida.")
                continue
    except Exception as e:
        print(f"Não foi possível calcular o IMC: {e}")
        continue