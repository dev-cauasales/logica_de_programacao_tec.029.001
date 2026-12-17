import os


os.system("cls")

# lista
cidades = [
    'Rio de Janeiro',
    'Goiânia',
    'Cuiabá',
    'Fortaleza',
    'Brasília',
    'Natal'
]

# ordena a lista em ordem alfabética
cidades.sort()

# exibe a lista em ordem alfabética
for cidade in cidades:
    print(cidade)