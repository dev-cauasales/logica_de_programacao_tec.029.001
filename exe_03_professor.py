# Crie im programa para um cinema, onde o usuario informa o nome e a idade, e em seguida, limpa o terminal e exibe uma lista de 5 filmes, suas respectivas salas e a classificação indicativa. O usuario devera escolher a sala do filme desejado, e o programa devera imprimir o ingresso e encerrar, caso o usuario tenha a idade minima para ver o filme. Senão, o programa deve bloquear a entrada do usuario e re-exibir o menu para que o mesmo possa escolher outro filme.

import os

nome = input("Informe seu nome: ").strip().title()
idade = int(input("Informe sua idade: "))
idade_minima = 0
filme = None
os.system('cls')

while True:
    print("Sala 1 - Filme: Brasileirinhas - Classificação: 18 anos")
    print("Sala 2 - Filme: O Abutre - Classificação: 16 anos")
    print("Sala 3 - Filme: Jogos vorazes - Classificação: 14 anos")
    print("Sala 4 - Filme: A Bela e a Fera - Classificação: 10 anos")
    print("Sala 5 - Filme: Toy Story - Classificação: 0 anos")
    sala = input("Escolha a sala do filme desejado: ").strip()
    os.system('cls')

    match sala:
        case "1":
            filme = "Brasileirinhas"
            idade_minima = 18
        case "2":
            filme = "O Abutre"
            idade_minima = 16
        case "3":
            filme = "Jogos vorazes"
            idade_minima = 14
        case "4":
            filme = "A Bela e a Fera"
            idade_minima = 10
        case "5":
            filme = "Toy Story"
            idade_minima = 0
        case _:
            print("Sala inválida. Tente novamente.")
            continue
    if idade >= idade_minima:
        print(f"Ingresso para {filme} liberado.🎟️")
        print("Tenha um bom filme!🍿")
        break
    else:
        print(f"Ingresso para {filme} proibido para {nome}.")
        print("Escolha outro filme.")
        
        continue    
