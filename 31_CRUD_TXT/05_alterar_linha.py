with open("exemplo.txt", "r") as arquivo:
    linhas = arquivo.readlines()

linhas[1] = "Linha modificada.\n"  # Altera a segunda linha

with open("exemplo.txt", "w") as arquivo:
    arquivo.writelines(linhas)  # Sobrescreve o arquivo
print("Linha alterada com sucesso!")