with open("exemplo.txt", "r") as arquivo:
    linhas = arquivo.readlines()  # Retorna uma lista de linhas
    for linha in linhas:
        print(linha.strip())  # strip() remove espaços extras