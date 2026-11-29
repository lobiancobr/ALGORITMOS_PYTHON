import os

if os.path.exists("exemplo.txt"):
    os.remove("exemplo.txt")
    print("Arquivo deletado com sucesso!")
else:
    print("O arquivo não existe.")