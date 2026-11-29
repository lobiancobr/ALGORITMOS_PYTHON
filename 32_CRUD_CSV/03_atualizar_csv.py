def atualizar_csv():
    linhas = []
    with open("dados.csv", "r", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
            if linha[0] == "2":  # Se for o ID do Bruno
                linha[3] = "Cientista de Dados"
            linhas.append(linha)

    with open("dados.csv", "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(linhas)  # Escreve todas as linhas de volta
    print("Registro atualizado com sucesso!")

atualizar_csv()
ler_csv()