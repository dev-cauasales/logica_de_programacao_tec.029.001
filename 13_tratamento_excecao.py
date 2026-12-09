# TRATAMENTO DE EXCEÇÃO
try:
    n1 = int(input("Informe um numero inteiro: "))
    print(f"O numero informado foi: {n1}")
except Exception as e:
     print(f"Não foi possivel verificar o numero informado. {e}")
     

