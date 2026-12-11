# TODO: exe_03.py
# Crie im programa para um cinema, onde o usuario informa o nome e a idade, e em seguida, limpa o terminal e exibe uma lista de 5 filmes, suas respectivas salas e a classificação indicativa. O usuario devera escolher a sala do filme desejado, e o programa devera imprimir o ingresso e encerrar, caso o usuario tenha a idade minima para ver o filme. Senão, o programa deve bloquear a entrada do usuario e re-exibir o menu para que o mesmo possa escolher outro filme.

nome = input("Informe seu nome: ").strip().title()
idade = int(input("Informe sua idade: "))

filmes = [
    {"titulo": "Brasileirinhas", "sala": 1, "classificacao": 18},
    {"titulo": "O Abutre", "sala": 2, "classificacao": 16},
    {"titulo": "Jogos vorazes", "sala": 3, "classificacao": 14},
    {"titulo": "A Bela e a Fera", "sala": 4, "classificacao": 10},
    {"titulo": "Toy Story", "sala": 5, "classificacao": 0}
]

while True:
    print("\nFilmes disponíveis:")
    for filme in filmes:
        print(f"{filme['sala']} - {filme['titulo']} (Classificação: {filme['classificacao']} anos)")

    try:
        sala_escolhida = int(input("Escolha a sala do filme desejado (1-5): "))
        filme_selecionado = next((filme for filme in filmes if filme["sala"] == sala_escolhida), None)

        if filme_selecionado is None:
            print("Sala inválida. Tente novamente.")
            continue

        if idade >= filme_selecionado["classificacao"]:
            print(f"\nIngresso para {filme_selecionado['titulo']}")
            print(f"Nome: {nome}")
            print(f"Idade: {idade}")
            print(f"Sala: {filme_selecionado['sala']}")
            break
        else:
            print(f"Desculpe, você não tem idade suficiente para assistir a {filme_selecionado['titulo']}.")
            continue
    except ValueError:
        print("Entrada inválida. Por favor, insira um número válido.")
        continue

