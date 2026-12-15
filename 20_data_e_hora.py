from datetime import datetime
import os



os.system("cls")
agora = datetime.now()
print("Data e hora atuais:", (agora.strftime("%d/%m/%Y %H:%M:%S")))