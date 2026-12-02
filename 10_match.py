x = float(input("Informe o valor de x:").replace(",", "."))
y = float(input("Informe o valor de y:").replace(",", "."))

# menu
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")
opcao = input("Opção desejada: ")

match opcao:
    case "1":
        resultado = x + y
        print(f"A soma de {x} e {y} é: {resultado}")
    case "2":
        resultado = x - y 
        print(f"A subtração de {x} e {y} é: {resultado}")
    case "3":
        resultado = x * y
        print(f"A multiplicação de {x} e {y} é: {resultado}")
    case "4":
        resultado = x / y
        print(f"A divisão de {x} e {y} é: {resultado}")
    case _:
        print("Opção inválida!")
        