# bibliotecas 
import os
import time


# tratamento de exceção
try:
    os.system('cls')
    n = int(input("informe um numero inteiro")) 
     
    while n > 0:
       os.system("cls")
       print(f"{n}...")
       n -= 1
       time.sleep(1)
    print("🍆")
except Exception as e:
    print(f"não foi possivel iniciar o contador. {e}.")