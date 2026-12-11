# importa bilioteca 
import os


# limpa terminal
os. system('cls')

# entrada de dados 
nome = input('informe seu nome: ').strip().title()
email = input('informe seu email: ').strip().title()
cpf = input('informe seu cpf: ').strip().title()

os.system('cls')

# saida de dados
print(f"nome: {nome}")
print(f"email: {email}")
print(f"cpf: {cpf}")